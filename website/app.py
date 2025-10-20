from flask import Flask, render_template, jsonify, request
from flask_cors import CORS
import sys
import os
import asyncio
import threading
from telegram import Update
from telegram.ext import Application

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.database import Database
from src.sports_service import SportsDataService
from src.config import BETTING_SITES, TELEGRAM_BOT_TOKEN
from src.bot import BetrixBot

app = Flask(__name__)
CORS(app)

db = Database()
sports = SportsDataService()

bot_instance = None
telegram_app = None
bot_initialized = False
bot_loop = None

async def async_initialize_bot():
    global bot_instance, telegram_app, bot_initialized
    if TELEGRAM_BOT_TOKEN and not bot_initialized:
        bot_instance = BetrixBot()
        telegram_app = bot_instance.app
        await telegram_app.initialize()
        bot_initialized = True
        print("✅ Telegram bot initialized in webhook mode")
    else:
        print("⚠️  Telegram bot not initialized (token missing or already initialized)")

def run_bot_loop():
    global bot_loop
    bot_loop = asyncio.new_event_loop()
    asyncio.set_event_loop(bot_loop)
    bot_loop.run_until_complete(async_initialize_bot())
    bot_loop.run_forever()

def initialize_bot():
    if TELEGRAM_BOT_TOKEN:
        bot_thread = threading.Thread(target=run_bot_loop, daemon=True)
        bot_thread.start()
        import time
        time.sleep(2)  # Wait for initialization

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/health')
def health():
    return jsonify({"status": "healthy", "service": "BETRIX"}), 200

@app.route('/telegram-webhook', methods=['POST'])
def telegram_webhook():
    if not telegram_app or not bot_initialized or not bot_loop:
        return jsonify({"error": "Bot not initialized"}), 503
    
    try:
        json_data = request.get_json(force=True)
        update = Update.de_json(json_data, telegram_app.bot)
        
        print(f"📥 Received update: {update.update_id}")
        
        # Schedule the update processing on the bot's event loop
        asyncio.run_coroutine_threadsafe(
            telegram_app.process_update(update),
            bot_loop
        ).result(timeout=30)
        
        print(f"✅ Processed update: {update.update_id}")
        return jsonify({"status": "ok"}), 200
    except Exception as e:
        print(f"❌ Error processing webhook: {e}")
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
    
    deployment_mode = os.getenv('REPL_DEPLOYMENT', 'false').lower() == 'true'
    
    if deployment_mode:
        print("🚀 Running in DEPLOYMENT mode (webhook)")
        app.run(host='0.0.0.0', port=5000, debug=False)
    else:
        print("🔧 Running in DEVELOPMENT mode (webhook)")
        app.run(host='0.0.0.0', port=5000, debug=True)
