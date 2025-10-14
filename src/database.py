import sqlite3
import json
from datetime import datetime
from typing import Optional, Dict, List

class Database:
    def __init__(self, db_path: str = "betrix.db"):
        self.db_path = db_path
        self.init_db()
    
    def get_connection(self):
        return sqlite3.connect(self.db_path)
    
    def init_db(self):
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                user_id INTEGER PRIMARY KEY,
                username TEXT,
                language TEXT DEFAULT 'en',
                persona TEXT DEFAULT 'casual',
                referral_code TEXT UNIQUE,
                referred_by INTEGER,
                tier TEXT DEFAULT 'basic',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                total_earnings REAL DEFAULT 0
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS betting_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER,
                match_info TEXT,
                prediction TEXT,
                odds REAL,
                result TEXT,
                timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users(user_id)
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS referrals (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                referrer_id INTEGER,
                referred_id INTEGER,
                commission_earned REAL DEFAULT 0,
                timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (referrer_id) REFERENCES users(user_id),
                FOREIGN KEY (referred_id) REFERENCES users(user_id)
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def create_user(self, user_id: int, username: Optional[str] = None, referred_by: Optional[int] = None) -> str:
        conn = self.get_connection()
        cursor = conn.cursor()
        
        referral_code = f"BETRIX{user_id}"
        
        try:
            cursor.execute('''
                INSERT INTO users (user_id, username, referral_code, referred_by)
                VALUES (?, ?, ?, ?)
            ''', (user_id, username, referral_code, referred_by))
            
            if referred_by:
                cursor.execute('''
                    INSERT INTO referrals (referrer_id, referred_id)
                    VALUES (?, ?)
                ''', (referred_by, user_id))
            
            conn.commit()
        except sqlite3.IntegrityError:
            pass
        finally:
            conn.close()
        
        return referral_code
    
    def get_user(self, user_id: int) -> Optional[Dict]:
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('SELECT * FROM users WHERE user_id = ?', (user_id,))
        row = cursor.fetchone()
        conn.close()
        
        if row:
            return {
                'user_id': row[0],
                'username': row[1],
                'language': row[2],
                'persona': row[3],
                'referral_code': row[4],
                'referred_by': row[5],
                'tier': row[6],
                'created_at': row[7],
                'total_earnings': row[8]
            }
        return None
    
    def update_user_settings(self, user_id: int, **kwargs):
        conn = self.get_connection()
        cursor = conn.cursor()
        
        valid_fields = ['language', 'persona', 'tier']
        updates = []
        values = []
        
        for key, value in kwargs.items():
            if key in valid_fields:
                updates.append(f"{key} = ?")
                values.append(value)
        
        if updates:
            values.append(user_id)
            query = f"UPDATE users SET {', '.join(updates)} WHERE user_id = ?"
            cursor.execute(query, values)
            conn.commit()
        
        conn.close()
    
    def add_betting_record(self, user_id: int, match_info: str, prediction: str, odds: float):
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO betting_history (user_id, match_info, prediction, odds)
            VALUES (?, ?, ?, ?)
        ''', (user_id, match_info, prediction, odds))
        
        conn.commit()
        conn.close()
    
    def get_user_stats(self, user_id: int) -> Dict:
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT COUNT(*) as total_bets,
                   COUNT(CASE WHEN result = 'win' THEN 1 END) as wins,
                   COUNT(CASE WHEN result = 'loss' THEN 1 END) as losses
            FROM betting_history
            WHERE user_id = ?
        ''', (user_id,))
        
        stats = cursor.fetchone()
        
        cursor.execute('''
            SELECT COUNT(*) as total_referrals, COALESCE(SUM(commission_earned), 0) as total_commission
            FROM referrals
            WHERE referrer_id = ?
        ''', (user_id,))
        
        ref_stats = cursor.fetchone()
        conn.close()
        
        return {
            'total_bets': stats[0],
            'wins': stats[1] or 0,
            'losses': stats[2] or 0,
            'total_referrals': ref_stats[0],
            'total_commission': ref_stats[1]
        }
