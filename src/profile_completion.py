"""
BETRIX Profile Completion System
Tracks and rewards profile completion with gamification
"""

from datetime import datetime, timedelta
from typing import Dict, List

class ProfileCompletionService:
    """Manage profile completion tracking and rewards"""
    
    def __init__(self, db):
        self.db = db
        self.init_completion_tables()
    
    def init_completion_tables(self):
        """Initialize profile completion tracking tables"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        # Profile completion milestones
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS profile_milestones (
                user_id INTEGER PRIMARY KEY,
                language_set INTEGER DEFAULT 0,
                country_set INTEGER DEFAULT 0,
                persona_set INTEGER DEFAULT 0,
                first_bet_tracked INTEGER DEFAULT 0,
                first_tip_viewed INTEGER DEFAULT 0,
                first_purchase INTEGER DEFAULT 0,
                referral_shared INTEGER DEFAULT 0,
                profile_photo_set INTEGER DEFAULT 0,
                completion_percentage INTEGER DEFAULT 0,
                last_prompt_date TEXT,
                prompts_dismissed INTEGER DEFAULT 0
            )
        ''')
        
        # Completion rewards claimed
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS completion_rewards (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER,
                reward_type TEXT,
                reward_value REAL,
                claimed_date TEXT,
                milestone_percentage INTEGER
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def calculate_completion(self, user_id: int) -> Dict:
        """Calculate profile completion percentage and next steps"""
        user_data = self.db.get_user(user_id)
        
        if not user_data:
            return {
                'percentage': 0,
                'completed_items': [],
                'pending_items': [],
                'next_reward': None,
            }
        
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        # Get or create milestones
        cursor.execute('SELECT * FROM profile_milestones WHERE user_id = ?', (user_id,))
        milestones = cursor.fetchone()
        
        if not milestones:
            cursor.execute('''
                INSERT INTO profile_milestones (user_id) VALUES (?)
            ''', (user_id,))
            conn.commit()
            milestones = cursor.execute('SELECT * FROM profile_milestones WHERE user_id = ?', (user_id,)).fetchone()
        
        conn.close()
        
        # Define completion items with XP rewards
        items = {
            'language_set': {'name': 'Set Language', 'xp': 5, 'emoji': '🌍'},
            'country_set': {'name': 'Set Country', 'xp': 10, 'emoji': '🏳️'},
            'persona_set': {'name': 'Choose AI Persona', 'xp': 10, 'emoji': '🤖'},
            'first_tip_viewed': {'name': 'View AI Tips', 'xp': 15, 'emoji': '💡'},
            'first_bet_tracked': {'name': 'Track First Bet', 'xp': 25, 'emoji': '📊'},
            'referral_shared': {'name': 'Share Referral', 'xp': 20, 'emoji': '🔗'},
            'first_purchase': {'name': 'Make Purchase', 'xp': 50, 'emoji': '💎'},
        }
        
        # Check completion status
        completed = []
        pending = []
        total_xp = 0
        
        # Check basic profile fields
        if user_data.get('language'):
            completed.append('language_set')
            total_xp += items['language_set']['xp']
        else:
            pending.append('language_set')
        
        if user_data.get('country'):
            completed.append('country_set')
            total_xp += items['country_set']['xp']
        else:
            pending.append('country_set')
        
        if user_data.get('persona'):
            completed.append('persona_set')
            total_xp += items['persona_set']['xp']
        else:
            pending.append('persona_set')
        
        # Check milestone achievements from database
        # Column mapping based on CREATE TABLE schema:
        # 0: user_id, 1: language_set, 2: country_set, 3: persona_set,
        # 4: first_bet_tracked, 5: first_tip_viewed, 6: first_purchase, 7: referral_shared, ...
        milestone_columns = {
            'first_bet_tracked': 4,
            'first_tip_viewed': 5,
            'first_purchase': 6,
            'referral_shared': 7,
        }
        
        for field, col_idx in milestone_columns.items():
            if milestones and milestones[col_idx]:
                completed.append(field)
                total_xp += items[field]['xp']
            else:
                pending.append(field)
        
        percentage = int((len(completed) / len(items)) * 100)
        
        # Determine next reward tier
        next_reward = None
        reward_tiers = [
            {'at': 25, 'reward': '🎁 Unlock Premium Tips', 'xp': 50},
            {'at': 50, 'reward': '💰 $5 Store Credit', 'xp': 100},
            {'at': 75, 'reward': '⭐ VIP Badge', 'xp': 200},
            {'at': 100, 'reward': '🏆 3-Day Premium Trial + $10 Credit', 'xp': 500},
        ]
        
        for tier in reward_tiers:
            if percentage < tier['at']:
                next_reward = tier
                break
        
        return {
            'percentage': percentage,
            'completed_items': completed,
            'pending_items': pending,
            'total_xp_earned': total_xp,
            'next_reward': next_reward,
            'items_detail': items,
            'visual_bar': self._create_visual_bar(percentage),
        }
    
    def _create_visual_bar(self, percentage: int) -> str:
        """Create visual progress bar"""
        filled = int(percentage / 10)
        empty = 10 - filled
        return '🟩' * filled + '⬜' * empty
    
    def mark_milestone(self, user_id: int, milestone_type: str):
        """Mark a milestone as completed"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        # Ensure milestone record exists
        cursor.execute('''
            INSERT OR IGNORE INTO profile_milestones (user_id) VALUES (?)
        ''', (user_id,))
        
        # Update specific milestone
        if milestone_type in ['language_set', 'country_set', 'persona_set', 
                              'first_bet_tracked', 'first_tip_viewed', 
                              'first_purchase', 'referral_shared']:
            cursor.execute(f'''
                UPDATE profile_milestones 
                SET {milestone_type} = 1 
                WHERE user_id = ?
            ''', (user_id,))
        
        conn.commit()
        conn.close()
    
    def should_show_prompt(self, user_id: int) -> bool:
        """Determine if we should show completion prompt (not too annoying)"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT last_prompt_date, prompts_dismissed 
            FROM profile_milestones 
            WHERE user_id = ?
        ''', (user_id,))
        
        result = cursor.fetchone()
        conn.close()
        
        if not result:
            return True
        
        last_prompt, dismissals = result
        
        # Don't prompt if dismissed more than 3 times
        if dismissals and dismissals >= 3:
            return False
        
        # Don't prompt more than once per day
        if last_prompt:
            try:
                last_date = datetime.fromisoformat(last_prompt)
                if datetime.now() - last_date < timedelta(days=1):
                    return False
            except:
                pass
        
        return True
    
    def record_prompt_shown(self, user_id: int):
        """Record that we showed a completion prompt"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT OR IGNORE INTO profile_milestones (user_id) VALUES (?)
        ''', (user_id,))
        
        cursor.execute('''
            UPDATE profile_milestones 
            SET last_prompt_date = ? 
            WHERE user_id = ?
        ''', (datetime.now().isoformat(), user_id))
        
        conn.commit()
        conn.close()
    
    def claim_reward(self, user_id: int, percentage: int, reward_type: str, reward_value: float):
        """Record reward claim"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        # Check if already claimed
        cursor.execute('''
            SELECT id FROM completion_rewards 
            WHERE user_id = ? AND milestone_percentage = ?
        ''', (user_id, percentage))
        
        if cursor.fetchone():
            conn.close()
            return False  # Already claimed
        
        cursor.execute('''
            INSERT INTO completion_rewards 
            (user_id, reward_type, reward_value, claimed_date, milestone_percentage)
            VALUES (?, ?, ?, ?, ?)
        ''', (user_id, reward_type, reward_value, datetime.now().isoformat(), percentage))
        
        conn.commit()
        conn.close()
        return True
    
    def get_completion_message(self, user_id: int, completion_data: Dict) -> str:
        """Generate beautiful completion status message"""
        percentage = completion_data['percentage']
        visual_bar = completion_data['visual_bar']
        next_reward = completion_data['next_reward']
        items = completion_data['items_detail']
        pending = completion_data['pending_items']
        
        message = f"""📊 **PROFILE COMPLETION**

{visual_bar} **{percentage}%** Complete

"""
        
        # Show next 3 pending items
        if pending:
            message += "**🎯 Complete These to Progress:**\n"
            for item_key in pending[:3]:
                item = items[item_key]
                message += f"{item['emoji']} {item['name']} → +{item['xp']} XP\n"
            message += "\n"
        
        # Show next reward
        if next_reward:
            message += f"**🎁 Next Reward at {next_reward['at']}%:**\n"
            message += f"{next_reward['reward']}\n"
            message += f"💎 Bonus: +{next_reward['xp']} XP\n\n"
        else:
            message += "🏆 **PROFILE COMPLETE!**\n\n"
        
        # Motivational message
        if percentage < 50:
            message += "💪 Keep going! Each step unlocks more features!"
        elif percentage < 100:
            message += "🔥 You're almost there! Finish strong!"
        else:
            message += "⭐ You're a BETRIX VIP! Enjoy all features!"
        
        return message
