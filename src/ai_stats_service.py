import sqlite3
from datetime import datetime, timedelta
from typing import Dict, List

class AIStatsService:
    """Track and display AI performance metrics for transparency"""
    
    def __init__(self, db):
        self.db = db
    
    def record_prediction(self, prediction_data: Dict):
        """Record an AI prediction"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        cursor.execute("""
            INSERT INTO ai_predictions (
                match_info, prediction, confidence, odds,
                predicted_at, match_time, sport, league
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            prediction_data.get("match_info"),
            prediction_data.get("prediction"),
            prediction_data.get("confidence", 0),
            prediction_data.get("odds", 0),
            datetime.now().isoformat(),
            prediction_data.get("match_time"),
            prediction_data.get("sport", "soccer"),
            prediction_data.get("league", "")
        ))
        
        conn.commit()
        conn.close()
    
    def update_prediction_result(self, prediction_id: int, result: str, actual_outcome: str = None):
        """Update prediction with actual result"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        cursor.execute("""
            UPDATE ai_predictions
            SET result = ?, actual_outcome = ?, settled_at = ?
            WHERE prediction_id = ?
        """, (result, actual_outcome, datetime.now().isoformat(), prediction_id))
        
        conn.commit()
        conn.close()
    
    def get_performance_stats(self, days: int = 30) -> Dict:
        """Get AI performance statistics"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        date_filter = (datetime.now() - timedelta(days=days)).isoformat()
        
        # Total predictions
        cursor.execute("""
            SELECT COUNT(*) FROM ai_predictions
            WHERE predicted_at >= ?
        """, (date_filter,))
        total_predictions = cursor.fetchone()[0]
        
        # Wins and losses
        cursor.execute("""
            SELECT 
                SUM(CASE WHEN result = 'won' THEN 1 ELSE 0 END) as wins,
                SUM(CASE WHEN result = 'lost' THEN 1 ELSE 0 END) as losses
            FROM ai_predictions
            WHERE predicted_at >= ? AND result IS NOT NULL
        """, (date_filter,))
        
        wins, losses = cursor.fetchone()
        wins = wins or 0
        losses = losses or 0
        
        # Average confidence
        cursor.execute("""
            SELECT AVG(confidence) FROM ai_predictions
            WHERE predicted_at >= ?
        """, (date_filter,))
        avg_confidence = cursor.fetchone()[0] or 0
        
        # Average odds
        cursor.execute("""
            SELECT AVG(odds) FROM ai_predictions
            WHERE predicted_at >= ?
        """, (date_filter,))
        avg_odds = cursor.fetchone()[0] or 0
        
        # Calculate profit (assuming $100 stake per tip)
        cursor.execute("""
            SELECT 
                SUM(CASE WHEN result = 'won' THEN (odds - 1) * 100 ELSE 0 END) -
                SUM(CASE WHEN result = 'lost' THEN 100 ELSE 0 END) as total_profit
            FROM ai_predictions
            WHERE predicted_at >= ? AND result IS NOT NULL
        """, (date_filter,))
        
        total_profit = cursor.fetchone()[0] or 0
        
        # Get current streak
        cursor.execute("""
            SELECT result FROM ai_predictions
            WHERE result IS NOT NULL
            ORDER BY settled_at DESC
            LIMIT 20
        """)
        
        recent_results = [r[0] for r in cursor.fetchall()]
        current_streak = 0
        if recent_results:
            streak_type = recent_results[0]
            for result in recent_results:
                if result == streak_type:
                    current_streak += 1
                else:
                    break
        
        conn.close()
        
        win_rate = (wins / (wins + losses) * 100) if (wins + losses) > 0 else 0
        roi = (total_profit / ((wins + losses) * 100) * 100) if (wins + losses) > 0 else 0
        
        return {
            "period_days": days,
            "total_predictions": total_predictions,
            "wins": wins,
            "losses": losses,
            "win_rate": win_rate,
            "avg_confidence": avg_confidence,
            "avg_odds": avg_odds,
            "total_profit": total_profit,
            "roi": roi,
            "current_streak": current_streak,
            "streak_type": recent_results[0] if recent_results else None
        }
    
    def get_performance_by_sport(self, days: int = 30) -> List[Dict]:
        """Get performance breakdown by sport"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        date_filter = (datetime.now() - timedelta(days=days)).isoformat()
        
        cursor.execute("""
            SELECT 
                sport,
                COUNT(*) as total,
                SUM(CASE WHEN result = 'won' THEN 1 ELSE 0 END) as wins,
                SUM(CASE WHEN result = 'lost' THEN 1 ELSE 0 END) as losses,
                AVG(confidence) as avg_confidence,
                AVG(odds) as avg_odds
            FROM ai_predictions
            WHERE predicted_at >= ? AND result IS NOT NULL
            GROUP BY sport
            ORDER BY total DESC
        """, (date_filter,))
        
        sports_stats = []
        for row in cursor.fetchall():
            sport, total, wins, losses, avg_conf, avg_odds = row
            win_rate = (wins / total * 100) if total > 0 else 0
            
            sports_stats.append({
                "sport": sport,
                "total_predictions": total,
                "wins": wins,
                "losses": losses,
                "win_rate": win_rate,
                "avg_confidence": avg_conf,
                "avg_odds": avg_odds
            })
        
        conn.close()
        return sports_stats
    
    def get_high_confidence_performance(self, min_confidence: int = 85, days: int = 30) -> Dict:
        """Get performance for high-confidence predictions only"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        date_filter = (datetime.now() - timedelta(days=days)).isoformat()
        
        cursor.execute("""
            SELECT 
                COUNT(*) as total,
                SUM(CASE WHEN result = 'won' THEN 1 ELSE 0 END) as wins,
                SUM(CASE WHEN result = 'lost' THEN 1 ELSE 0 END) as losses,
                AVG(confidence) as avg_confidence
            FROM ai_predictions
            WHERE predicted_at >= ? AND confidence >= ? AND result IS NOT NULL
        """, (date_filter, min_confidence))
        
        total, wins, losses, avg_conf = cursor.fetchone()
        total = total or 0
        wins = wins or 0
        losses = losses or 0
        
        win_rate = (wins / total * 100) if total > 0 else 0
        
        conn.close()
        
        return {
            "min_confidence": min_confidence,
            "total_predictions": total,
            "wins": wins,
            "losses": losses,
            "win_rate": win_rate,
            "avg_confidence": avg_conf or 0
        }
