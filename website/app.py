from flask import Flask, render_template, jsonify, request
from flask_cors import CORS
import sys
import os
import asyncio
from queue import Queue
from threading import Thread
from telegram import Update
from telegram.ext import Application

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.database import Database
from src.sports_service import SportsDataService
from src.config import BETTING_SITES, TELEGRAM_BOT_TOKEN
from src.bot import BetrixBot
from src.self_healing import self_healing_monitor
from src.watchdog import system_watchdog

app = Flask(__name__)
CORS(app)

db = Database()
sports = SportsDataService()

# Bot state
bot_instance = None
telegram_app = None
update_queue = Queue()
processing_thread = None

def process_updates():
    """Background thread to process Telegram updates"""
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    
    global bot_instance, telegram_app
    bot_instance = BetrixBot()
    telegram_app = bot_instance.app
    
    async def init_and_process():
        await telegram_app.initialize()
        print("✅ Telegram bot initialized in webhook mode")
        
        while True:
            try:
                update_data = await asyncio.get_event_loop().run_in_executor(
                    None, update_queue.get, True, None
                )
                
                if update_data is None:  # Shutdown signal
                    break
                
                update = Update.de_json(update_data, telegram_app.bot)
                print(f"📥 Processing update: {update.update_id}")
                await telegram_app.process_update(update)
                print(f"✅ Processed update: {update.update_id}")
            except Exception as e:
                print(f"❌ Error processing update: {e}")
                import traceback
                traceback.print_exc()
                
                # Log error to self-healing monitor
                self_healing_monitor.log_error(
                    error_type=type(e).__name__,
                    error_message=str(e),
                    context={"update_id": update.update_id if 'update' in locals() else "unknown"}
                )
    
    try:
        loop.run_until_complete(init_and_process())
    finally:
        loop.close()

def initialize_bot():
    """Start the background bot processing thread"""
    global processing_thread
    if TELEGRAM_BOT_TOKEN and processing_thread is None:
        processing_thread = Thread(target=process_updates, daemon=True)
        processing_thread.start()
        import time
        time.sleep(2)  # Wait for bot initialization
        print("🚀 Bot processing thread started")
    else:
        print("⚠️  Bot not started (token missing or already running)")

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/health')
def health():
    """Enhanced health check with self-healing status"""
    health_report = self_healing_monitor.get_health_report()
    health_report["service"] = "BETRIX"
    health_report["bot_initialized"] = telegram_app is not None
    return jsonify(health_report), 200

@app.route('/api/diagnostics')
def diagnostics():
    """AI-powered error analytics and system diagnostics"""
    analytics = self_healing_monitor.get_error_analytics()
    return jsonify({
        "success": True,
        "data": analytics
    })

@app.route('/api/error-logs')
def error_logs():
    """Recent error logs with AI insights"""
    recent_errors = list(self_healing_monitor.error_history)[-20:]
    return jsonify({
        "success": True,
        "data": {
            "errors": recent_errors,
            "total_logged": len(self_healing_monitor.error_history),
            "auto_fixes_available": len(self_healing_monitor.recovery_actions)
        }
    })

@app.route('/api/watchdog-status')
def watchdog_status():
    """System watchdog monitoring status"""
    status = system_watchdog.get_status()
    return jsonify({
        "success": True,
        "data": status
    })

@app.route('/telegram-webhook', methods=['POST'])
def telegram_webhook():
    """Non-blocking webhook handler - queues updates for background processing"""
    if not telegram_app:
        return jsonify({"error": "Bot not initialized"}), 503
    
    try:
        json_data = request.get_json(force=True)
        
        # Non-blocking: queue the update for background processing
        update_queue.put(json_data)
        
        # Return immediately - don't block Flask
        return jsonify({"status": "ok"}), 200
    except Exception as e:
        print(f"❌ Error receiving webhook: {e}")
        import traceback
        traceback.print_exc()
        return jsonify({"error": str(e)}), 500

@app.route('/api/live-matches')
def get_live_matches():
    matches = sports.get_live_matches()
    return jsonify({"success": True, "data": matches})

@app.route('/api/upcoming-matches')
def get_upcoming_matches():
    matches = sports.get_upcoming_matches()
    return jsonify({"success": True, "data": matches})

@app.route('/api/betting-tips')
def get_betting_tips():
    tips = sports.get_betting_tips()
    return jsonify({"success": True, "data": tips})

@app.route('/api/affiliate-links')
def get_affiliate_links():
    return jsonify({"success": True, "data": BETTING_SITES})

@app.route('/api/stats')
def get_platform_stats():
    conn = db.get_connection()
    total_users = conn.execute("SELECT COUNT(*) FROM users").fetchone()[0]
    total_bets = conn.execute("SELECT COUNT(*) FROM betting_history").fetchone()[0]
    total_referrals = conn.execute("SELECT COUNT(*) FROM referrals").fetchone()[0]
    conn.close()
    
    return jsonify({
        "success": True,
        "data": {
            "total_users": total_users,
            "total_bets": total_bets,
            "total_referrals": total_referrals
        }
    })

if __name__ == '__main__':
    print("🌐 BETRIX Website starting...")
    print("📊 Live odds dashboard available at http://0.0.0.0:5000")
    
    initialize_bot()
    
    # Start watchdog monitoring
    system_watchdog.start()
    
    deployment_mode = os.getenv('REPL_DEPLOYMENT', 'false').lower() == 'true'
    
    if deployment_mode:
        print("🚀 Running in DEPLOYMENT mode (webhook)")
        app.run(host='0.0.0.0', port=5000, debug=False)
    else:
        print("🔧 Running in DEVELOPMENT mode (webhook)")
        # Disable Flask reloader to prevent event loop issues
        app.run(host='0.0.0.0', port=5000, debug=False, use_reloader=False)
