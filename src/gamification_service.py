import sqlite3
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Tuple

class GamificationService:
    """Handles achievements, badges, levels, XP, and leaderboards"""
    
    def __init__(self, db):
        self.db = db
        self.achievements = self._init_achievements()
        self.levels = self._init_levels()
    
    def _init_achievements(self) -> Dict:
        """Define all available achievements"""
        return {
            "first_blood": {
                "id": "first_blood",
                "name": "First Blood",
                "description": "Win your first bet",
                "emoji": "🎯",
                "points": 100,
                "xp": 50,
                "discount": 0,
                "requirement": {"wins": 1}
            },
            "hat_trick": {
                "id": "hat_trick",
                "name": "Hat Trick",
                "description": "Win 3 bets in a single day",
                "emoji": "⚽",
                "points": 250,
                "xp": 150,
                "discount": 5,
                "requirement": {"daily_wins": 3}
            },
            "perfect_week": {
                "id": "perfect_week",
                "name": "Perfect Week",
                "description": "Win 7 bets in a row",
                "emoji": "🏅",
                "points": 500,
                "xp": 500,
                "discount": 20,
                "requirement": {"win_streak": 7}
            },
            "big_winner": {
                "id": "big_winner",
                "name": "Big Winner",
                "description": "Win $500+ in a week",
                "emoji": "💰",
                "points": 1000,
                "xp": 750,
                "discount": 25,
                "requirement": {"weekly_profit": 500}
            },
            "social_butterfly": {
                "id": "social_butterfly",
                "name": "Social Butterfly",
                "description": "Refer 10 friends",
                "emoji": "🦋",
                "points": 2000,
                "xp": 1000,
                "discount": 30,
                "requirement": {"referrals": 10}
            },
            "whale": {
                "id": "whale",
                "name": "The Whale",
                "description": "Spend $1,000+ total",
                "emoji": "🐋",
                "points": 5000,
                "xp": 2500,
                "discount": 50,
                "requirement": {"total_spent": 1000},
                "special_reward": "vvip_trial_1month"
            },
            "unstoppable": {
                "id": "unstoppable",
                "name": "Unstoppable",
                "description": "15 win streak",
                "emoji": "🔥",
                "points": 3000,
                "xp": 2000,
                "discount": 40,
                "requirement": {"win_streak": 15}
            },
            "diamond_hands": {
                "id": "diamond_hands",
                "name": "Diamond Hands",
                "description": "Make 100 bets total",
                "emoji": "💎",
                "points": 1500,
                "xp": 1200,
                "discount": 35,
                "requirement": {"total_bets": 100}
            }
        }
    
    def _init_levels(self) -> List[Dict]:
        """Define level progression system"""
        return [
            {"level": 1, "name": "Rookie", "emoji": "🌱", "min_xp": 0, "benefits": "Basic access"},
            {"level": 2, "name": "Beginner", "emoji": "📚", "min_xp": 100, "benefits": "5% bonus points"},
            {"level": 3, "name": "Amateur", "emoji": "🎯", "min_xp": 300, "benefits": "10% bonus points"},
            {"level": 4, "name": "Intermediate", "emoji": "⚡", "min_xp": 600, "benefits": "15% bonus points"},
            {"level": 5, "name": "Advanced", "emoji": "🎖️", "min_xp": 1000, "benefits": "20% bonus points + Priority support"},
            {"level": 6, "name": "Expert", "emoji": "⭐", "min_xp": 1500, "benefits": "25% bonus points + VIP tips"},
            {"level": 7, "name": "Master", "emoji": "🏆", "min_xp": 2500, "benefits": "30% bonus points + Early access"},
            {"level": 8, "name": "Legend", "emoji": "👑", "min_xp": 4000, "benefits": "40% bonus points + Personal consultant"},
            {"level": 9, "name": "God Tier", "emoji": "🔥", "min_xp": 6000, "benefits": "50% bonus points + All premium features"}
        ]
    
    def get_user_stats(self, user_id: int) -> Dict:
        """Get comprehensive user gamification stats"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        # Get user XP and level
        cursor.execute("""
            SELECT total_xp, gamification_points, current_streak, best_streak, 
                   total_wins, total_bets, total_profit
            FROM users WHERE user_id = ?
        """, (user_id,))
        
        user_data = cursor.fetchone()
        if not user_data:
            return None
        
        total_xp, points, streak, best_streak, wins, bets, profit = user_data
        
        # Calculate level
        current_level = self._calculate_level(total_xp or 0)
        next_level = self._get_next_level(current_level)
        
        # Get achievements
        cursor.execute("""
            SELECT achievement_id, unlocked_at 
            FROM user_achievements 
            WHERE user_id = ?
            ORDER BY unlocked_at DESC
        """, (user_id,))
        
        achievements = cursor.fetchall()
        
        # Get rank
        cursor.execute("""
            SELECT COUNT(*) + 1 
            FROM users 
            WHERE total_profit > ?
        """, (profit or 0,))
        
        rank = cursor.fetchone()[0]
        
        return {
            "user_id": user_id,
            "level": current_level,
            "next_level": next_level,
            "total_xp": total_xp or 0,
            "points": points or 0,
            "current_streak": streak or 0,
            "best_streak": best_streak or 0,
            "total_wins": wins or 0,
            "total_bets": bets or 0,
            "total_profit": profit or 0,
            "achievements": achievements,
            "rank": rank
        }
    
    def _calculate_level(self, xp: int) -> Dict:
        """Calculate user level from XP"""
        for i in range(len(self.levels) - 1, -1, -1):
            if xp >= self.levels[i]["min_xp"]:
                return self.levels[i]
        return self.levels[0]
    
    def _get_next_level(self, current_level: Dict) -> Optional[Dict]:
        """Get next level info"""
        current_index = next((i for i, l in enumerate(self.levels) if l["level"] == current_level["level"]), 0)
        if current_index < len(self.levels) - 1:
            return self.levels[current_index + 1]
        return None
    
    def check_and_award_achievements(self, user_id: int, event_type: str, event_data: Dict = None) -> List[Dict]:
        """Check if user unlocked new achievements and award them"""
        stats = self.get_user_stats(user_id)
        if not stats:
            return []
        
        unlocked = []
        
        for achievement_id, achievement in self.achievements.items():
            # Check if already unlocked
            if any(a[0] == achievement_id for a in stats["achievements"]):
                continue
            
            # Check requirements
            if self._check_achievement_requirement(achievement, stats, event_type, event_data):
                self._award_achievement(user_id, achievement)
                unlocked.append(achievement)
        
        return unlocked
    
    def _check_achievement_requirement(self, achievement: Dict, stats: Dict, event_type: str, event_data: Dict) -> bool:
        """Check if achievement requirements are met"""
        req = achievement["requirement"]
        
        if "wins" in req and stats["total_wins"] >= req["wins"]:
            return True
        
        if "win_streak" in req and stats["current_streak"] >= req["win_streak"]:
            return True
        
        if "total_bets" in req and stats["total_bets"] >= req["total_bets"]:
            return True
        
        if "total_spent" in req:
            # Check total spending from orders
            conn = self.db.get_connection()
            cursor = conn.cursor()
            cursor.execute("""
                SELECT SUM(total_amount) 
                FROM orders 
                WHERE user_id = ? AND status = 'completed'
            """, (stats["user_id"],))
            total_spent = cursor.fetchone()[0] or 0
            if total_spent >= req["total_spent"]:
                return True
        
        if "weekly_profit" in req and event_type == "weekly_check":
            if event_data and event_data.get("weekly_profit", 0) >= req["weekly_profit"]:
                return True
        
        if "daily_wins" in req and event_type == "daily_check":
            if event_data and event_data.get("daily_wins", 0) >= req["daily_wins"]:
                return True
        
        if "referrals" in req:
            conn = self.db.get_connection()
            cursor = conn.cursor()
            cursor.execute("""
                SELECT COUNT(*) 
                FROM users 
                WHERE referred_by = ?
            """, (stats["user_id"],))
            referral_count = cursor.fetchone()[0]
            if referral_count >= req["referrals"]:
                return True
        
        return False
    
    def _award_achievement(self, user_id: int, achievement: Dict):
        """Award achievement to user"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        # Record achievement
        cursor.execute("""
            INSERT INTO user_achievements (user_id, achievement_id, unlocked_at)
            VALUES (?, ?, ?)
        """, (user_id, achievement["id"], datetime.now().isoformat()))
        
        # Award points and XP
        cursor.execute("""
            UPDATE users 
            SET gamification_points = gamification_points + ?,
                total_xp = total_xp + ?
            WHERE user_id = ?
        """, (achievement["points"], achievement["xp"], user_id))
        
        conn.commit()
    
    def add_xp(self, user_id: int, amount: int, reason: str = ""):
        """Add XP to user"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        cursor.execute("""
            UPDATE users 
            SET total_xp = total_xp + ?
            WHERE user_id = ?
        """, (amount, user_id))
        
        # Log XP gain
        cursor.execute("""
            INSERT INTO xp_history (user_id, amount, reason, created_at)
            VALUES (?, ?, ?, ?)
        """, (user_id, amount, reason, datetime.now().isoformat()))
        
        conn.commit()
    
    def get_leaderboard(self, time_period: str = "week", limit: int = 10) -> List[Dict]:
        """Get top users leaderboard"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        if time_period == "week":
            date_filter = (datetime.now() - timedelta(days=7)).isoformat()
        elif time_period == "month":
            date_filter = (datetime.now() - timedelta(days=30)).isoformat()
        elif time_period == "all":
            date_filter = "1970-01-01"
        else:
            date_filter = (datetime.now() - timedelta(days=7)).isoformat()
        
        # Get top performers by profit
        cursor.execute("""
            SELECT 
                u.user_id,
                u.username,
                u.total_profit,
                u.total_wins,
                u.total_bets,
                u.current_streak,
                u.best_streak,
                u.total_xp,
                COUNT(DISTINCT ua.achievement_id) as achievement_count
            FROM users u
            LEFT JOIN user_achievements ua ON u.user_id = ua.user_id
            WHERE u.total_bets > 0
            GROUP BY u.user_id
            ORDER BY u.total_profit DESC
            LIMIT ?
        """, (limit,))
        
        results = cursor.fetchall()
        
        leaderboard = []
        for i, row in enumerate(results, 1):
            user_id, username, profit, wins, bets, streak, best_streak, xp, achievements = row
            win_rate = (wins / bets * 100) if bets > 0 else 0
            level = self._calculate_level(xp or 0)
            
            leaderboard.append({
                "rank": i,
                "user_id": user_id,
                "username": username or f"User{user_id}",
                "profit": profit or 0,
                "wins": wins or 0,
                "bets": bets or 0,
                "win_rate": win_rate,
                "current_streak": streak or 0,
                "best_streak": best_streak or 0,
                "level": level,
                "achievements": achievements
            })
        
        return leaderboard
