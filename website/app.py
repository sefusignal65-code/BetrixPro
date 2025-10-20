from flask import Flask, render_template, jsonify, request
from flask_cors import CORS
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.database import Database
from src.sports_service import SportsDataService
from src.config import BETTING_SITES

app = Flask(__name__)
CORS(app)

db = Database()
sports = SportsDataService()

@app.route('/')
def index():
    return render_template('index.html')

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
    app.run(host='0.0.0.0', port=5000, debug=True)
