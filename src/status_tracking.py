"""
BETRIX Status Tracking System
Real-time tracking for withdrawals, KYC, transactions with progress indicators
Addresses: UX transparency, payout delays, verification bottlenecks
"""

from datetime import datetime, timedelta
from typing import Dict, List, Optional
from enum import Enum

class TransactionStatus(Enum):
    INITIATED = "initiated"
    PROCESSING = "processing"
    REVIEW = "under_review"
    APPROVED = "approved"
    COMPLETED = "completed"
    FAILED = "failed"
    CANCELLED = "cancelled"

class KYCStatus(Enum):
    NOT_STARTED = "not_started"
    DOCUMENTS_UPLOADED = "documents_uploaded"
    AUTOMATED_CHECK = "automated_verification"
    MANUAL_REVIEW = "manual_review"
    APPROVED = "approved"
    REJECTED = "rejected"
    RESUBMIT_REQUIRED = "resubmit_required"

class StatusTrackingService:
    """Comprehensive status tracking with real-time updates and ETAs"""
    
    def __init__(self, db):
        self.db = db
        self.init_tracking_tables()
    
    def init_tracking_tables(self):
        """Initialize all status tracking tables"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS withdrawal_tracking (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                amount REAL NOT NULL,
                currency TEXT DEFAULT 'USD',
                status TEXT DEFAULT 'initiated',
                initiated_date TEXT,
                processed_date TEXT,
                completed_date TEXT,
                estimated_completion TEXT,
                current_step INTEGER DEFAULT 1,
                total_steps INTEGER DEFAULT 4,
                provider TEXT,
                transaction_id TEXT,
                notes TEXT,
                last_update TEXT
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS kyc_tracking (
                user_id INTEGER PRIMARY KEY,
                status TEXT DEFAULT 'not_started',
                documents_submitted INTEGER DEFAULT 0,
                automated_check_status TEXT,
                manual_review_status TEXT,
                submission_date TEXT,
                review_started_date TEXT,
                completion_date TEXT,
                estimated_completion TEXT,
                rejection_reason TEXT,
                current_step INTEGER DEFAULT 1,
                total_steps INTEGER DEFAULT 5,
                last_update TEXT,
                agent_assigned TEXT
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS transaction_tracking (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                transaction_type TEXT,
                amount REAL,
                status TEXT DEFAULT 'initiated',
                initiated_date TEXT,
                completed_date TEXT,
                estimated_completion TEXT,
                provider TEXT,
                error_message TEXT,
                retry_count INTEGER DEFAULT 0,
                last_update TEXT
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS status_notifications (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                tracking_type TEXT,
                tracking_id INTEGER,
                message TEXT,
                sent_date TEXT,
                acknowledged INTEGER DEFAULT 0
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def create_withdrawal_tracking(self, user_id: int, amount: float, currency: str = 'USD', 
                                   provider: str = 'Stripe') -> int:
        """Create new withdrawal tracking entry"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        now = datetime.now().isoformat()
        eta = (datetime.now() + timedelta(hours=24)).isoformat()
        
        cursor.execute('''
            INSERT INTO withdrawal_tracking 
            (user_id, amount, currency, status, initiated_date, estimated_completion, 
             provider, current_step, total_steps, last_update)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (user_id, amount, currency, 'initiated', now, eta, provider, 1, 4, now))
        
        withdrawal_id = cursor.lastrowid
        conn.commit()
        conn.close()
        
        self._send_status_notification(
            user_id, 'withdrawal', withdrawal_id,
            f"💰 Withdrawal request received: {currency} {amount:.2f}\n"
            f"📍 Step 1/4: Security verification\n"
            f"⏱ Estimated completion: 24 hours\n"
            f"🔔 You'll receive updates at each step"
        )
        
        return withdrawal_id
    
    def update_withdrawal_status(self, withdrawal_id: int, new_status: str, 
                                 current_step: Optional[int] = None, notes: Optional[str] = None):
        """Update withdrawal status with progress tracking"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        now = datetime.now().isoformat()
        updates = {'last_update': now, 'status': new_status}
        
        if current_step:
            updates['current_step'] = current_step
        if notes:
            updates['notes'] = notes
        if new_status == 'completed':
            updates['completed_date'] = now
        
        set_clause = ', '.join([f"{k} = ?" for k in updates.keys()])
        values = list(updates.values()) + [withdrawal_id]
        
        cursor.execute(f'''
            UPDATE withdrawal_tracking 
            SET {set_clause}
            WHERE id = ?
        ''', values)
        
        cursor.execute('SELECT user_id, amount, currency, current_step FROM withdrawal_tracking WHERE id = ?', 
                      (withdrawal_id,))
        withdrawal = cursor.fetchone()
        
        conn.commit()
        conn.close()
        
        if withdrawal:
            self._send_withdrawal_update(withdrawal[0], withdrawal_id, new_status, 
                                        withdrawal[3], withdrawal[1], withdrawal[2])
    
    def get_withdrawal_status(self, withdrawal_id: int) -> Optional[Dict]:
        """Get detailed withdrawal status with progress visualization"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('SELECT * FROM withdrawal_tracking WHERE id = ?', (withdrawal_id,))
        row = cursor.fetchone()
        conn.close()
        
        if not row:
            return None
        
        step_names = [
            "🔒 Security Verification",
            "🏦 Payment Processing",
            "✅ Compliance Check",
            "💸 Transfer to Account"
        ]
        
        current_step = row[9]
        total_steps = row[10]
        
        progress_bar = self._create_progress_bar(current_step, total_steps)
        status_emoji = self._get_status_emoji(row[3])
        
        return {
            'id': row[0],
            'amount': row[2],
            'currency': row[3],
            'status': row[4],
            'status_display': f"{status_emoji} {row[4].upper().replace('_', ' ')}",
            'initiated_date': row[5],
            'estimated_completion': row[8],
            'current_step': current_step,
            'total_steps': total_steps,
            'step_name': step_names[current_step - 1] if current_step <= len(step_names) else "Processing",
            'progress_bar': progress_bar,
            'progress_percentage': int((current_step / total_steps) * 100),
            'provider': row[11],
            'transaction_id': row[12],
            'notes': row[13]
        }
    
    def get_user_withdrawals(self, user_id: int, limit: int = 10) -> List[Dict]:
        """Get all withdrawals for a user"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT * FROM withdrawal_tracking 
            WHERE user_id = ? 
            ORDER BY initiated_date DESC 
            LIMIT ?
        ''', (user_id, limit))
        
        withdrawals = []
        for row in cursor.fetchall():
            withdrawals.append({
                'id': row[0],
                'amount': row[2],
                'currency': row[3],
                'status': row[4],
                'date': row[5],
                'eta': row[8]
            })
        
        conn.close()
        return withdrawals
    
    def create_kyc_tracking(self, user_id: int):
        """Initialize KYC tracking for user"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        now = datetime.now().isoformat()
        
        cursor.execute('''
            INSERT OR IGNORE INTO kyc_tracking 
            (user_id, status, current_step, total_steps, last_update)
            VALUES (?, ?, ?, ?, ?)
        ''', (user_id, 'not_started', 1, 5, now))
        
        conn.commit()
        conn.close()
    
    def update_kyc_status(self, user_id: int, new_status: str, current_step: Optional[int] = None,
                         rejection_reason: Optional[str] = None):
        """Update KYC verification status"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        now = datetime.now().isoformat()
        eta = (datetime.now() + timedelta(hours=48)).isoformat()
        
        updates = {'status': new_status, 'last_update': now}
        
        if current_step:
            updates['current_step'] = current_step
        if rejection_reason:
            updates['rejection_reason'] = rejection_reason
        if new_status == 'approved':
            updates['completion_date'] = now
        if new_status in ['automated_check', 'manual_review']:
            updates['estimated_completion'] = eta
        
        set_clause = ', '.join([f"{k} = ?" for k in updates.keys()])
        values = list(updates.values()) + [user_id]
        
        cursor.execute(f'''
            UPDATE kyc_tracking 
            SET {set_clause}
            WHERE user_id = ?
        ''', values)
        
        conn.commit()
        conn.close()
        
        self._send_kyc_update(user_id, new_status, current_step, rejection_reason)
    
    def get_kyc_status(self, user_id: int) -> Dict:
        """Get detailed KYC status with progress"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('SELECT * FROM kyc_tracking WHERE user_id = ?', (user_id,))
        row = cursor.fetchone()
        conn.close()
        
        if not row:
            self.create_kyc_tracking(user_id)
            return self.get_kyc_status(user_id)
        
        step_names = [
            "📋 Document Upload",
            "🤖 Automated Verification",
            "👤 Manual Review",
            "✅ Final Approval",
            "🎉 Account Verified"
        ]
        
        current_step = row[10]
        total_steps = row[11]
        status = row[1]
        
        progress_bar = self._create_progress_bar(current_step, total_steps)
        status_emoji = self._get_kyc_status_emoji(status)
        
        return {
            'status': status,
            'status_display': f"{status_emoji} {status.upper().replace('_', ' ')}",
            'documents_submitted': row[2],
            'submission_date': row[5],
            'estimated_completion': row[8],
            'current_step': current_step,
            'total_steps': total_steps,
            'step_name': step_names[current_step - 1] if current_step <= len(step_names) else "Processing",
            'progress_bar': progress_bar,
            'progress_percentage': int((current_step / total_steps) * 100),
            'rejection_reason': row[9],
            'agent_assigned': row[13]
        }
    
    def _create_progress_bar(self, current: int, total: int, length: int = 10) -> str:
        """Create visual progress bar"""
        filled = int((current / total) * length)
        empty = length - filled
        return f"[{'█' * filled}{'░' * empty}] {current}/{total}"
    
    def _get_status_emoji(self, status: str) -> str:
        """Get emoji for withdrawal status"""
        status_emojis = {
            'initiated': '🔵',
            'processing': '⏳',
            'under_review': '🔍',
            'approved': '✅',
            'completed': '✅',
            'failed': '❌',
            'cancelled': '🚫'
        }
        return status_emojis.get(status, '🔵')
    
    def _get_kyc_status_emoji(self, status: str) -> str:
        """Get emoji for KYC status"""
        status_emojis = {
            'not_started': '⚪',
            'documents_uploaded': '📄',
            'automated_verification': '🤖',
            'manual_review': '👤',
            'approved': '✅',
            'rejected': '❌',
            'resubmit_required': '🔄'
        }
        return status_emojis.get(status, '⚪')
    
    def _send_status_notification(self, user_id: int, tracking_type: str, 
                                  tracking_id: int, message: str):
        """Send status update notification"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        now = datetime.now().isoformat()
        
        cursor.execute('''
            INSERT INTO status_notifications 
            (user_id, tracking_type, tracking_id, message, sent_date)
            VALUES (?, ?, ?, ?, ?)
        ''', (user_id, tracking_type, tracking_id, message, now))
        
        conn.commit()
        conn.close()
    
    def _send_withdrawal_update(self, user_id: int, withdrawal_id: int, status: str,
                               current_step: int, amount: float, currency: str):
        """Send withdrawal status update"""
        step_messages = {
            1: f"💰 Step 1/4: Security verification in progress",
            2: f"🏦 Step 2/4: Payment processing initiated",
            3: f"✅ Step 3/4: Compliance check passed",
            4: f"💸 Step 4/4: Transfer to your account"
        }
        
        if status == 'completed':
            message = f"✅ Withdrawal Complete!\n{currency} {amount:.2f} has been sent to your account."
        elif status == 'failed':
            message = f"❌ Withdrawal Failed\nPlease contact support for assistance."
        else:
            message = step_messages.get(current_step, f"Status: {status}")
        
        self._send_status_notification(user_id, 'withdrawal', withdrawal_id, message)
    
    def _send_kyc_update(self, user_id: int, status: str, current_step: Optional[int], 
                        rejection_reason: Optional[str] = None):
        """Send KYC status update"""
        messages = {
            'documents_uploaded': "📄 Documents received! Starting automated verification...",
            'automated_verification': "🤖 Automated verification in progress (ETA: 2-4 hours)",
            'manual_review': "👤 Manual review by our team (ETA: 24-48 hours)",
            'approved': "✅ KYC Approved! Your account is now fully verified.",
            'rejected': f"❌ Verification unsuccessful: {rejection_reason or 'Please resubmit documents'}",
            'resubmit_required': "🔄 Please resubmit your documents with corrections"
        }
        
        message = messages.get(status, f"Status update: {status}")
        self._send_status_notification(user_id, 'kyc', user_id, message)
    
    def get_pending_notifications(self, user_id: int) -> List[Dict]:
        """Get unacknowledged notifications for user"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT id, tracking_type, tracking_id, message, sent_date
            FROM status_notifications 
            WHERE user_id = ? AND acknowledged = 0
            ORDER BY sent_date DESC
        ''', (user_id,))
        
        notifications = []
        for row in cursor.fetchall():
            notifications.append({
                'id': row[0],
                'type': row[1],
                'tracking_id': row[2],
                'message': row[3],
                'date': row[4]
            })
        
        conn.close()
        return notifications
    
    def acknowledge_notification(self, notification_id: int):
        """Mark notification as acknowledged"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            UPDATE status_notifications 
            SET acknowledged = 1 
            WHERE id = ?
        ''', (notification_id,))
        
        conn.commit()
        conn.close()
