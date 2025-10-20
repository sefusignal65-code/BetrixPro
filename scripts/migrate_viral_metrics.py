"""
Migrate viral_metrics table to add UNIQUE constraint
"""

import sys
import sqlite3
sys.path.append('.')

def migrate_database():
    conn = sqlite3.connect('betrix.db')
    cursor = conn.cursor()
    
    print("🔧 Migrating viral_metrics table...")
    
    # Drop existing table if it exists
    cursor.execute('DROP TABLE IF EXISTS viral_metrics')
    
    # Create new table with UNIQUE constraint
    cursor.execute('''
        CREATE TABLE viral_metrics (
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
    
    print("✅ Migration completed successfully!")
    print("   - viral_metrics table recreated with UNIQUE constraint on metric_date")

if __name__ == "__main__":
    migrate_database()
