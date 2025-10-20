import sqlite3
from datetime import datetime
from typing import Dict, List, Optional

class BetTrackingService:
    """Track user bets with live updates and status"""
    
    def __init__(self, db):
        self.db = db
    
    def create_bet(self, user_id: int, bet_data: Dict) -> int:
        """Create a new tracked bet"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        cursor.execute("""
            INSERT INTO tracked_bets (
                user_id, match_info, bet_type, selection, 
                odds, stake, potential_win, status, 
                ai_confidence, match_start_time, created_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            user_id,
            bet_data.get("match_info"),
            bet_data.get("bet_type", "single"),
            bet_data.get("selection"),
            bet_data.get("odds", 0),
            bet_data.get("stake", 0),
            bet_data.get("stake", 0) * bet_data.get("odds", 0),
            "pending",
            bet_data.get("ai_confidence", 0),
            bet_data.get("match_start_time"),
            datetime.now().isoformat()
        ))
        
        bet_id = cursor.lastrowid
        conn.commit()
        conn.close()
        
        return bet_id
    
    def get_active_bets(self, user_id: int) -> List[Dict]:
        """Get all active (pending/live) bets for user"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        cursor.execute("""
            SELECT bet_id, match_info, bet_type, selection, odds, 
                   stake, potential_win, status, ai_confidence, 
                   match_start_time, current_score, live_status, created_at
            FROM tracked_bets
            WHERE user_id = ? AND status IN ('pending', 'live')
            ORDER BY match_start_time ASC
        """, (user_id,))
        
        bets = []
        for row in cursor.fetchall():
            bets.append({
                "bet_id": row[0],
                "match_info": row[1],
                "bet_type": row[2],
                "selection": row[3],
                "odds": row[4],
                "stake": row[5],
                "potential_win": row[6],
                "status": row[7],
                "ai_confidence": row[8],
                "match_start_time": row[9],
                "current_score": row[10],
                "live_status": row[11],
                "created_at": row[12]
            })
        
        conn.close()
        return bets
    
    def get_bet_history(self, user_id: int, limit: int = 10) -> List[Dict]:
        """Get completed bets history"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        cursor.execute("""
            SELECT bet_id, match_info, selection, odds, stake, 
                   potential_win, status, result_amount, created_at, settled_at
            FROM tracked_bets
            WHERE user_id = ? AND status IN ('won', 'lost', 'void')
            ORDER BY settled_at DESC
            LIMIT ?
        """, (user_id, limit))
        
        history = []
        for row in cursor.fetchall():
            history.append({
                "bet_id": row[0],
                "match_info": row[1],
                "selection": row[2],
                "odds": row[3],
                "stake": row[4],
                "potential_win": row[5],
                "status": row[6],
                "result_amount": row[7],
                "created_at": row[8],
                "settled_at": row[9]
            })
        
        conn.close()
        return history
    
    def update_bet_status(self, bet_id: int, status: str, current_score: str = None, result_amount: float = None):
        """Update bet status and current state"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        updates = ["status = ?"]
        params = [status]
        
        if current_score:
            updates.append("current_score = ?")
            params.append(current_score)
        
        if status in ['won', 'lost', 'void']:
            updates.append("settled_at = ?")
            params.append(datetime.now().isoformat())
            
            if result_amount is not None:
                updates.append("result_amount = ?")
                params.append(result_amount)
        
        params.append(bet_id)
        
        query = f"UPDATE tracked_bets SET {', '.join(updates)} WHERE bet_id = ?"
        cursor.execute(query, params)
        
        conn.commit()
        conn.close()
    
    def get_user_bet_summary(self, user_id: int) -> Dict:
        """Get summary of user's betting activity"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        # Total bets
        cursor.execute("""
            SELECT COUNT(*), SUM(stake)
            FROM tracked_bets
            WHERE user_id = ?
        """, (user_id,))
        total_bets, total_staked = cursor.fetchone()
        
        # Won bets
        cursor.execute("""
            SELECT COUNT(*), SUM(result_amount)
            FROM tracked_bets
            WHERE user_id = ? AND status = 'won'
        """, (user_id,))
        won_bets, total_won = cursor.fetchone()
        
        # Active bets value
        cursor.execute("""
            SELECT COUNT(*), SUM(stake), SUM(potential_win)
            FROM tracked_bets
            WHERE user_id = ? AND status IN ('pending', 'live')
        """, (user_id,))
        active_count, active_stake, active_potential = cursor.fetchone()
        
        conn.close()
        
        win_rate = (won_bets / total_bets * 100) if total_bets and total_bets > 0 else 0
        net_profit = (total_won or 0) - (total_staked or 0)
        
        return {
            "total_bets": total_bets or 0,
            "won_bets": won_bets or 0,
            "win_rate": win_rate,
            "total_staked": total_staked or 0,
            "total_won": total_won or 0,
            "net_profit": net_profit,
            "active_bets": active_count or 0,
            "active_stake": active_stake or 0,
            "active_potential": active_potential or 0
        }
    
    def cancel_bet(self, bet_id: int, user_id: int) -> bool:
        """Cancel a pending bet"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        cursor.execute("""
            UPDATE tracked_bets 
            SET status = 'cancelled', settled_at = ?
            WHERE bet_id = ? AND user_id = ? AND status = 'pending'
        """, (datetime.now().isoformat(), bet_id, user_id))
        
        affected = cursor.rowcount
        conn.commit()
        conn.close()
        
        return affected > 0
