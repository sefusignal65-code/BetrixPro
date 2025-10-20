"""
BETRIX Viral Marketing System
Enables rapid bot growth through referrals, challenges, and social sharing
"""

import random
import string
from datetime import datetime, timedelta
from typing import Dict, List, Optional

class ViralMarketingService:
    def __init__(self, db):
        self.db = db
        self.init_viral_tables()
    
    def init_viral_tables(self):
        """Initialize viral marketing database tables"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        # Viral challenges table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS viral_challenges (
                challenge_id TEXT PRIMARY KEY,
                name TEXT NOT NULL,
                description TEXT,
                reward_type TEXT,
                reward_amount REAL,
                start_date TEXT,
                end_date TEXT,
                participants INTEGER DEFAULT 0,
                shares INTEGER DEFAULT 0,
                conversions INTEGER DEFAULT 0,
                status TEXT DEFAULT 'active'
            )
        ''')
        
        # Challenge participants
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS challenge_participants (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                challenge_id TEXT,
                user_id INTEGER,
                joined_date TEXT,
                referrals_count INTEGER DEFAULT 0,
                reward_earned REAL DEFAULT 0,
                completed INTEGER DEFAULT 0,
                FOREIGN KEY (challenge_id) REFERENCES viral_challenges(challenge_id)
            )
        ''')
        
        # Viral shares tracking
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS viral_shares (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER,
                share_type TEXT,
                content_type TEXT,
                platform TEXT,
                share_date TEXT,
                clicks INTEGER DEFAULT 0,
                conversions INTEGER DEFAULT 0
            )
        ''')
        
        # Success stories
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS success_stories (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER,
                story_type TEXT,
                amount_won REAL,
                description TEXT,
                created_date TEXT,
                shares INTEGER DEFAULT 0,
                approved INTEGER DEFAULT 1
            )
        ''')
        
        # Viral metrics
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS viral_metrics (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                metric_date TEXT UNIQUE NOT NULL,
                new_users INTEGER DEFAULT 0,
                viral_signups INTEGER DEFAULT 0,
                total_shares INTEGER DEFAULT 0,
                challenge_completions INTEGER DEFAULT 0,
                viral_coefficient REAL DEFAULT 0
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def generate_shareable_message(self, user_id: int, content_type: str = "referral") -> Dict:
        """Generate shareable marketing content"""
        user_data = self.db.get_user(user_id)
        referral_code = user_data['referral_code']
        
        templates = {
            "referral": {
                "title": "🎰 Join BETRIX - AI Betting Assistant",
                "message": f"""🚀 I'm using BETRIX for AI-powered betting tips!

💰 **Get Started & Earn:**
• AI predictions with up to 85% accuracy
• Live match tracking & analysis
• 70+ bookmakers worldwide
• Crypto & local payments
• Earn commissions on referrals!

🎁 **Join now & get bonus XP:**
👉 https://t.me/BETRIXBot?start={referral_code}

#BettingTips #SportsBetting #AIBetting""",
                "cta": f"Start with BETRIX: https://t.me/BETRIXBot?start={referral_code}"
            },
            "win": {
                "title": "🏆 Big Win with BETRIX!",
                "message": """💰 Just won big using BETRIX AI tips!

Their AI predictions are 🔥🔥🔥

🎯 Features I love:
• Real-time AI analysis
• Multi-sport coverage
• Live odds comparison
• Instant payouts

Try it yourself:
👉 https://t.me/BETRIXBot

#BettingWin #SportsBetting #BETRIX""",
                "cta": "Try BETRIX AI: https://t.me/BETRIXBot"
            },
            "challenge": {
                "title": "🏆 Join the BETRIX Challenge!",
                "message": f"""🔥 BETRIX Referral Challenge is LIVE!

💵 **Win Big:**
• Top 10 referrers win cash prizes
• Refer 5 friends = $20 bonus
• Refer 10 friends = $50 bonus
• Refer 25+ friends = $150 bonus!

⏰ Limited time only!

Join now:
👉 https://t.me/BETRIXBot?start={referral_code}

#Challenge #Giveaway #BETRIX""",
                "cta": f"Join Challenge: https://t.me/BETRIXBot?start={referral_code}"
            },
            "achievement": {
                "title": "🎖️ Achievement Unlocked!",
                "message": """🏅 Just unlocked a new achievement on BETRIX!

The gamification system is addictive 🎮

📊 Track your progress:
• XP levels & badges
• Global leaderboards
• Bet tracking
• Rewards system

Level up with me:
👉 https://t.me/BETRIXBot

#Achievement #Gamification #BETRIX""",
                "cta": "Start Gaming: https://t.me/BETRIXBot"
            }
        }
        
        return templates.get(content_type, templates["referral"])
    
    def create_viral_challenge(self, name: str, description: str, 
                              reward_type: str, reward_amount: float,
                              duration_days: int = 7) -> str:
        """Create a new viral challenge"""
        challenge_id = f"CHALLENGE-{random.randint(10000, 99999)}"
        start_date = datetime.now().isoformat()
        end_date = (datetime.now() + timedelta(days=duration_days)).isoformat()
        
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO viral_challenges 
            (challenge_id, name, description, reward_type, reward_amount, 
             start_date, end_date, status)
            VALUES (?, ?, ?, ?, ?, ?, ?, 'active')
        ''', (challenge_id, name, description, reward_type, reward_amount,
              start_date, end_date))
        
        conn.commit()
        conn.close()
        
        return challenge_id
    
    def join_challenge(self, user_id: int, challenge_id: str) -> bool:
        """User joins a viral challenge"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        # Check if already joined
        cursor.execute('''
            SELECT id FROM challenge_participants 
            WHERE user_id = ? AND challenge_id = ?
        ''', (user_id, challenge_id))
        
        if cursor.fetchone():
            conn.close()
            return False
        
        # Join challenge
        cursor.execute('''
            INSERT INTO challenge_participants 
            (challenge_id, user_id, joined_date)
            VALUES (?, ?, ?)
        ''', (challenge_id, user_id, datetime.now().isoformat()))
        
        # Update participants count
        cursor.execute('''
            UPDATE viral_challenges 
            SET participants = participants + 1 
            WHERE challenge_id = ?
        ''', (challenge_id,))
        
        conn.commit()
        conn.close()
        return True
    
    def get_active_challenges(self) -> List[Dict]:
        """Get all active viral challenges"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT * FROM viral_challenges 
            WHERE status = 'active' AND end_date > ?
            ORDER BY start_date DESC
        ''', (datetime.now().isoformat(),))
        
        challenges = []
        for row in cursor.fetchall():
            challenges.append({
                'challenge_id': row[0],
                'name': row[1],
                'description': row[2],
                'reward_type': row[3],
                'reward_amount': row[4],
                'start_date': row[5],
                'end_date': row[6],
                'participants': row[7],
                'shares': row[8],
                'conversions': row[9]
            })
        
        conn.close()
        return challenges
    
    def get_challenge_leaderboard(self, challenge_id: str, limit: int = 10) -> List[Dict]:
        """Get challenge leaderboard"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT cp.user_id, cp.referrals_count, cp.reward_earned, u.username
            FROM challenge_participants cp
            LEFT JOIN users u ON cp.user_id = u.user_id
            WHERE cp.challenge_id = ?
            ORDER BY cp.referrals_count DESC
            LIMIT ?
        ''', (challenge_id, limit))
        
        leaderboard = []
        for idx, row in enumerate(cursor.fetchall(), 1):
            leaderboard.append({
                'rank': idx,
                'user_id': row[0],
                'referrals': row[1],
                'reward_earned': row[2],
                'username': row[3] or 'Anonymous'
            })
        
        conn.close()
        return leaderboard
    
    def track_share(self, user_id: int, share_type: str, 
                   content_type: str, platform: str = "telegram") -> int:
        """Track viral shares"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO viral_shares 
            (user_id, share_type, content_type, platform, share_date)
            VALUES (?, ?, ?, ?, ?)
        ''', (user_id, share_type, content_type, platform, datetime.now().isoformat()))
        
        share_id = cursor.lastrowid
        
        # Update daily metrics
        today = datetime.now().date().isoformat()
        cursor.execute('''
            INSERT INTO viral_metrics (metric_date, total_shares)
            VALUES (?, 1)
            ON CONFLICT(metric_date) DO UPDATE SET
            total_shares = total_shares + 1
        ''', (today,))
        
        conn.commit()
        conn.close()
        
        return share_id
    
    def create_success_story(self, user_id: int, story_type: str, 
                           amount_won: float, description: str) -> int:
        """Create a success story for viral marketing"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO success_stories 
            (user_id, story_type, amount_won, description, created_date)
            VALUES (?, ?, ?, ?, ?)
        ''', (user_id, story_type, amount_won, description, datetime.now().isoformat()))
        
        story_id = cursor.lastrowid
        conn.commit()
        conn.close()
        
        return story_id
    
    def get_success_stories(self, limit: int = 5) -> List[Dict]:
        """Get approved success stories for social proof"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT ss.*, u.username 
            FROM success_stories ss
            LEFT JOIN users u ON ss.user_id = u.user_id
            WHERE ss.approved = 1
            ORDER BY ss.created_date DESC
            LIMIT ?
        ''', (limit,))
        
        stories = []
        for row in cursor.fetchall():
            stories.append({
                'story_id': row[0],
                'user_id': row[1],
                'story_type': row[2],
                'amount_won': row[3],
                'description': row[4],
                'created_date': row[5],
                'shares': row[6],
                'username': row[8] or 'Anonymous User'
            })
        
        conn.close()
        return stories
    
    def get_referral_tier_rewards(self) -> Dict:
        """Get tiered referral rewards"""
        return {
            "tiers": [
                {"count": 1, "reward": 5, "description": "First Friend Bonus"},
                {"count": 3, "reward": 15, "description": "Social Starter"},
                {"count": 5, "reward": 30, "description": "Community Builder"},
                {"count": 10, "reward": 75, "description": "Growth Leader"},
                {"count": 25, "reward": 200, "description": "Viral Champion"},
                {"count": 50, "reward": 500, "description": "Influencer Status"},
                {"count": 100, "reward": 1200, "description": "Marketing Master"}
            ],
            "commission_rate": 0.30,  # 30% of referral purchases
            "lifetime_value": True
        }
    
    def calculate_referral_rewards(self, user_id: int) -> Dict:
        """Calculate earned and pending referral rewards"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        # Get total referrals
        cursor.execute('''
            SELECT COUNT(*), COALESCE(SUM(commission_earned), 0)
            FROM referrals 
            WHERE referrer_id = ?
        ''', (user_id,))
        
        total_referrals, total_commissions = cursor.fetchone()
        conn.close()
        
        tiers = self.get_referral_tier_rewards()
        earned_bonuses = 0
        next_tier = None
        
        for tier in tiers['tiers']:
            if total_referrals >= tier['count']:
                earned_bonuses += tier['reward']
            else:
                next_tier = tier
                break
        
        return {
            'total_referrals': total_referrals,
            'total_commissions': total_commissions,
            'tier_bonuses': earned_bonuses,
            'total_earned': total_commissions + earned_bonuses,
            'next_tier': next_tier,
            'progress_to_next': total_referrals if next_tier else None
        }
    
    def get_viral_metrics(self, days: int = 7) -> Dict:
        """Get viral marketing metrics"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        start_date = (datetime.now() - timedelta(days=days)).date().isoformat()
        
        cursor.execute('''
            SELECT 
                SUM(new_users),
                SUM(viral_signups),
                SUM(total_shares),
                AVG(viral_coefficient)
            FROM viral_metrics 
            WHERE metric_date >= ?
        ''', (start_date,))
        
        row = cursor.fetchone()
        conn.close()
        
        return {
            'period_days': days,
            'new_users': row[0] or 0,
            'viral_signups': row[1] or 0,
            'total_shares': row[2] or 0,
            'viral_coefficient': row[3] or 0,
            'organic_rate': (row[1] / row[0] * 100) if row[0] else 0
        }
    
    def generate_invite_link(self, user_id: int, campaign: str = "general") -> str:
        """Generate trackable invite link"""
        user_data = self.db.get_user(user_id)
        referral_code = user_data['referral_code']
        return f"https://t.me/BETRIXBot?start={referral_code}_{campaign}"
    
    def get_share_templates(self) -> List[Dict]:
        """Get pre-made share templates"""
        return [
            {
                "id": "quick_tip",
                "title": "💡 Quick Tip Share",
                "text": "🎯 Just got a winning tip from BETRIX AI!\n\nTheir predictions are 🔥\n\nTry it: https://t.me/BETRIXBot",
                "use_case": "After receiving a tip"
            },
            {
                "id": "achievement",
                "title": "🏆 Achievement Share",
                "text": "🎖️ Level up on BETRIX!\n\nGamified betting is next level 🎮\n\nJoin: https://t.me/BETRIXBot",
                "use_case": "After unlocking achievement"
            },
            {
                "id": "win_story",
                "title": "💰 Win Story",
                "text": "💸 Big win using BETRIX AI!\n\n85% accuracy = profits 📈\n\nStart winning: https://t.me/BETRIXBot",
                "use_case": "After winning bet"
            },
            {
                "id": "referral",
                "title": "🤝 Referral Invite",
                "text": "🚀 Join me on BETRIX!\n\n• AI betting tips\n• 70+ bookmakers\n• Earn referral bonuses\n\nSign up: https://t.me/BETRIXBot",
                "use_case": "General invitation"
            }
        ]
