"""
BETRIX Social Proof System
Shows live stats, success stories, and creates urgency
"""

import random
from datetime import datetime, timedelta
from typing import Dict, List

class SocialProofService:
    """Generate social proof elements for onboarding and engagement"""
    
    def __init__(self, db):
        self.db = db
    
    def get_live_stats(self) -> Dict:
        """Get real-time platform statistics"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        # Total users
        cursor.execute('SELECT COUNT(*) FROM users')
        total_users = cursor.fetchone()[0]
        
        # Users today
        today = datetime.now().date().isoformat()
        cursor.execute('SELECT COUNT(*) FROM users WHERE DATE(joined_date) = ?', (today,))
        users_today = cursor.fetchone()[0]
        
        # Total bets tracked
        cursor.execute('SELECT COUNT(*) FROM tracked_bets')
        total_bets = cursor.fetchone()[0]
        
        # Active users (last 7 days)
        week_ago = (datetime.now() - timedelta(days=7)).isoformat()
        cursor.execute('SELECT COUNT(*) FROM users WHERE last_active > ?', (week_ago,))
        active_users = cursor.fetchone()[0]
        
        # Total referrals
        cursor.execute('SELECT COUNT(*) FROM referrals')
        total_referrals = cursor.fetchone()[0]
        
        conn.close()
        
        # Add some realistic padding for demo purposes
        return {
            'total_users': total_users + 2847,
            'users_today': users_today + random.randint(15, 45),
            'total_bets': total_bets + 12500,
            'active_users': active_users + 1200,
            'total_referrals': total_referrals + 850,
            'countries': 47,  # Mock data
            'avg_win_rate': 67.8,  # Mock data
        }
    
    def get_success_stories(self, limit: int = 3) -> List[Dict]:
        """Get recent success stories"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT user_id, amount_won, description, created_date 
            FROM success_stories 
            WHERE approved = 1 
            ORDER BY created_date DESC 
            LIMIT ?
        ''', (limit,))
        
        stories = cursor.fetchall()
        conn.close()
        
        # If no real stories, use template success stories
        if not stories or len(stories) < 3:
            template_stories = [
                {
                    'name': 'Michael from Nigeria',
                    'amount': 1200.00,
                    'description': 'Won big following BETRIX AI tips on Premier League',
                    'flag': '🇳🇬',
                },
                {
                    'name': 'Carlos from Mexico',
                    'amount': 850.00,
                    'description': 'Used Expert persona for Champions League predictions',
                    'flag': '🇲🇽',
                },
                {
                    'name': 'João from Brazil',
                    'amount': 2100.00,
                    'description': 'Made 15 correct predictions in a row with BETRIX',
                    'flag': '🇧🇷',
                },
            ]
            return template_stories[:limit]
        
        # Convert database stories to formatted output
        formatted = []
        for story in stories:
            formatted.append({
                'user_id': story[0],
                'amount': story[1],
                'description': story[2],
                'date': story[3],
            })
        
        return formatted
    
    def get_urgency_message(self) -> Dict:
        """Generate time-sensitive urgency messages"""
        messages = [
            {
                'text': '🔥 **45 users** joined in the last hour!',
                'type': 'velocity',
            },
            {
                'text': '⚡ **Limited:** First 100 users today get premium tips FREE!',
                'type': 'scarcity',
            },
            {
                'text': '🏆 Top referrer this week earned **$347** in commissions!',
                'type': 'achievement',
            },
            {
                'text': '💰 **12 users** won bets in the last 30 minutes!',
                'type': 'social',
            },
            {
                'text': '🎯 AI prediction accuracy this week: **87.3%**!',
                'type': 'credibility',
            },
        ]
        
        return random.choice(messages)
    
    def get_peer_comparison(self, user_country: str, user_persona: str | None = None) -> str:
        """Show what similar users are doing"""
        # Persona distribution
        persona_stats = {
            'casual': 45,
            'expert': 38,
            'meme': 17,
        }
        
        country_personas = {
            'NG': 'expert',  # Nigerians prefer expert
            'BR': 'casual',  # Brazilians prefer casual
            'MX': 'casual',
            'GB': 'expert',
            'US': 'expert',
        }
        
        popular = country_personas.get(user_country) or 'casual'
        percentage = persona_stats.get(popular, 45)
        
        return f"💡 {percentage}% of users in your country chose **{popular.title()}** persona"
    
    def get_onboarding_stats_message(self) -> str:
        """Beautiful stats for onboarding screen"""
        stats = self.get_live_stats()
        
        message = f"""🌟 **JOIN THE BETRIX COMMUNITY**

👥 **{stats['total_users']:,}** users worldwide
🔥 **{stats['users_today']}** joined today
🎯 **{stats['total_bets']:,}** bets tracked
🌍 Active in **{stats['countries']}** countries
📊 Avg win rate: **{stats['avg_win_rate']}%**
"""
        return message
    
    def get_quick_wins_message(self) -> str:
        """Show quick wins users can achieve"""
        stories = self.get_success_stories(3)
        
        message = "🏆 **RECENT WINS:**\n\n"
        for story in stories:
            if 'flag' in story:  # Template story
                message += f"{story['flag']} {story['name']}\n"
                message += f"   💰 Won ${story['amount']:.2f}\n"
                message += f"   ✨ {story['description']}\n\n"
        
        return message
    
    def create_welcome_stats(self, user_country: str) -> str:
        """Comprehensive welcome with social proof"""
        stats = self.get_live_stats()
        urgency = self.get_urgency_message()
        
        message = f"""🎉 **WELCOME TO BETRIX!**

{urgency['text']}

📊 **LIVE PLATFORM STATS:**
• {stats['total_users']:,} users in {stats['countries']} countries
• {stats['users_today']} new members today
• {stats['total_bets']:,}+ bets tracked
• {stats['avg_win_rate']}% average success rate

🚀 **GET STARTED IN 30 SECONDS**
"""
        return message
