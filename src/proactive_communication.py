"""
BETRIX Proactive Communication System
Automated notifications for delays, issues, and important updates
Addresses: Lack of transparency, user anxiety, communication gaps
"""

from datetime import datetime, timedelta
from typing import Dict, List, Optional

class ProactiveCommunication:
    """Sends proactive notifications to users about delays and issues"""
    
    def __init__(self, db):
        self.db = db
        self.init_communication_tables()
    
    def init_communication_tables(self):
        """Initialize proactive communication tables"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS proactive_notifications (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                notification_type TEXT,
                priority TEXT,
                title TEXT,
                message TEXT,
                created_date TEXT,
                sent_date TEXT,
                acknowledged INTEGER DEFAULT 0,
                related_id INTEGER
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS notification_preferences (
                user_id INTEGER PRIMARY KEY,
                withdrawal_updates INTEGER DEFAULT 1,
                kyc_updates INTEGER DEFAULT 1,
                system_alerts INTEGER DEFAULT 1,
                marketing INTEGER DEFAULT 0,
                delay_notifications INTEGER DEFAULT 1
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def send_withdrawal_delay_notice(self, user_id: int, withdrawal_id: int, 
                                     current_hours: int, eta_hours: int) -> None:
        """Notify user of withdrawal delay"""
        title = "⏱️ Withdrawal Update"
        message = (
            f"Your withdrawal request #{withdrawal_id} is taking longer than usual.\n\n"
            f"📍 Current processing time: {current_hours} hours\n"
            f"⏱️ New estimated completion: {eta_hours} hours\n\n"
            f"This delay is due to additional compliance verification.\n"
            f"We appreciate your patience and will notify you of any updates.\n\n"
            f"💬 Questions? Contact support: /support"
        )
        
        self._create_notification(user_id, 'withdrawal_delay', 'high',
                                 title, message, withdrawal_id)
    
    def send_kyc_delay_notice(self, user_id: int, submission_hours: int) -> None:
        """Notify user of KYC verification delay"""
        title = "📄 Verification Update"
        message = (
            f"Your identity verification is taking longer than expected.\n\n"
            f"⏱️ Time since submission: {submission_hours} hours\n"
            f"📍 Current status: Manual review in progress\n\n"
            f"Common reasons for delays:\n"
            f"• High volume of verification requests\n"
            f"• Additional documentation needed\n"
            f"• Manual review for quality assurance\n\n"
            f"💡 You can check real-time status: /verify\n"
            f"📞 Need help? Contact support: /support"
        )
        
        self._create_notification(user_id, 'kyc_delay', 'medium',
                                 title, message)
    
    def send_system_maintenance_notice(self, user_ids: List[int], 
                                      feature: str, downtime_minutes: int,
                                      start_time: str) -> None:
        """Notify users of scheduled maintenance"""
        title = "🔧 Scheduled Maintenance"
        message = (
            f"We'll be performing maintenance on {feature}.\n\n"
            f"🕐 Start time: {start_time}\n"
            f"⏱️ Expected duration: {downtime_minutes} minutes\n\n"
            f"During this time, {feature} will be temporarily unavailable.\n"
            f"All other features will continue to work normally.\n\n"
            f"We apologize for any inconvenience!"
        )
        
        for user_id in user_ids:
            self._create_notification(user_id, 'maintenance', 'medium',
                                     title, message)
    
    def send_integration_outage_notice(self, user_ids: List[int],
                                      provider: str, affected_features: List[str]) -> None:
        """Notify users of third-party service outage"""
        title = f"⚠️ {provider} Service Update"
        message = (
            f"We're experiencing issues with our {provider} integration.\n\n"
            f"🔴 Affected features:\n"
        )
        
        for feature in affected_features:
            message += f"  • {feature}\n"
        
        message += (
            f"\n💡 Alternatives:\n"
            f"  • Try a different payment method\n"
            f"  • Check back in 30 minutes\n"
            f"  • Use /status for real-time updates\n\n"
            f"Our team is working with {provider} to resolve this quickly."
        )
        
        for user_id in user_ids:
            self._create_notification(user_id, 'integration_outage', 'high',
                                     title, message)
    
    def send_payout_status_update(self, user_id: int, withdrawal_id: int,
                                  new_status: str, eta: Optional[str] = None) -> None:
        """Send proactive payout status update"""
        status_messages = {
            'processing': {
                'title': '⏳ Withdrawal Processing',
                'message': 'Your withdrawal is now being processed. '
                          'Funds should arrive within 24-48 hours.'
            },
            'approved': {
                'title': '✅ Withdrawal Approved',
                'message': 'Great news! Your withdrawal has been approved and '
                          'is being transferred to your account.'
            },
            'completed': {
                'title': '💸 Withdrawal Complete',
                'message': 'Your withdrawal has been completed successfully. '
                          'Please check your account.'
            },
            'under_review': {
                'title': '🔍 Additional Review Required',
                'message': 'Your withdrawal requires additional verification for security. '
                          'This is a standard compliance check and should be complete within 24 hours.'
            }
        }
        
        info = status_messages.get(new_status, {
            'title': '📋 Withdrawal Update',
            'message': f'Status changed to: {new_status}'
        })
        
        message = info['message']
        if eta:
            message += f"\n\n⏱️ Estimated completion: {eta}"
        
        message += f"\n\n🆔 Withdrawal ID: #{withdrawal_id}"
        message += "\n📍 Track status: /withdrawals"
        
        self._create_notification(user_id, 'payout_update', 'medium',
                                 info['title'], message, withdrawal_id)
    
    def send_account_milestone_notice(self, user_id: int, milestone: str,
                                     reward: str) -> None:
        """Celebrate user milestones"""
        title = "🎉 Milestone Achieved!"
        message = (
            f"Congratulations! You've reached a new milestone:\n\n"
            f"🏆 {milestone}\n\n"
            f"🎁 Your reward: {reward}\n\n"
            f"Keep up the great work! Check your rewards in /wallet"
        )
        
        self._create_notification(user_id, 'milestone', 'low',
                                 title, message)
    
    def send_security_alert(self, user_id: int, alert_type: str,
                           details: str) -> None:
        """Send security-related alerts"""
        title = "🔐 Security Alert"
        message = (
            f"We detected {alert_type} on your account.\n\n"
            f"📋 Details: {details}\n\n"
            f"✅ If this was you, no action needed.\n"
            f"❌ If this wasn't you, please contact support immediately.\n\n"
            f"📞 Support: /support"
        )
        
        self._create_notification(user_id, 'security_alert', 'urgent',
                                 title, message)
    
    def _create_notification(self, user_id: int, notification_type: str,
                            priority: str, title: str, message: str,
                            related_id: Optional[int] = None) -> None:
        """Create and queue notification"""
        # Check user preferences
        if not self._should_send_notification(user_id, notification_type):
            return
        
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        now = datetime.now().isoformat()
        
        cursor.execute('''
            INSERT INTO proactive_notifications 
            (user_id, notification_type, priority, title, message, 
             created_date, sent_date, related_id)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        ''', (user_id, notification_type, priority, title, message, 
              now, now, related_id))
        
        conn.commit()
        conn.close()
    
    def _should_send_notification(self, user_id: int, notification_type: str) -> bool:
        """Check if user wants this type of notification"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT withdrawal_updates, kyc_updates, system_alerts, delay_notifications
            FROM notification_preferences 
            WHERE user_id = ?
        ''', (user_id,))
        
        row = cursor.fetchone()
        conn.close()
        
        if not row:
            return True  # Default to sending if no preferences set
        
        type_map = {
            'withdrawal_delay': row[0],
            'payout_update': row[0],
            'kyc_delay': row[1],
            'maintenance': row[2],
            'integration_outage': row[2],
            'security_alert': 1  # Always send security alerts
        }
        
        return type_map.get(notification_type, row[3]) == 1
    
    def get_user_notifications(self, user_id: int, 
                              unread_only: bool = False) -> List[Dict]:
        """Get notifications for user"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        if unread_only:
            cursor.execute('''
                SELECT id, notification_type, priority, title, message, 
                       created_date, related_id
                FROM proactive_notifications 
                WHERE user_id = ? AND acknowledged = 0
                ORDER BY created_date DESC
            ''', (user_id,))
        else:
            cursor.execute('''
                SELECT id, notification_type, priority, title, message, 
                       created_date, related_id
                FROM proactive_notifications 
                WHERE user_id = ?
                ORDER BY created_date DESC
                LIMIT 20
            ''', (user_id,))
        
        notifications = []
        for row in cursor.fetchall():
            notifications.append({
                'id': row[0],
                'type': row[1],
                'priority': row[2],
                'title': row[3],
                'message': row[4],
                'date': row[5],
                'related_id': row[6]
            })
        
        conn.close()
        return notifications
    
    def acknowledge_notification(self, notification_id: int) -> None:
        """Mark notification as read"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            UPDATE proactive_notifications 
            SET acknowledged = 1 
            WHERE id = ?
        ''', (notification_id,))
        
        conn.commit()
        conn.close()
    
    def update_notification_preferences(self, user_id: int, preferences: Dict) -> None:
        """Update user notification preferences"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO notification_preferences 
            (user_id, withdrawal_updates, kyc_updates, system_alerts, 
             marketing, delay_notifications)
            VALUES (?, ?, ?, ?, ?, ?)
            ON CONFLICT(user_id) DO UPDATE SET
                withdrawal_updates = ?,
                kyc_updates = ?,
                system_alerts = ?,
                marketing = ?,
                delay_notifications = ?
        ''', (
            user_id,
            preferences.get('withdrawal_updates', 1),
            preferences.get('kyc_updates', 1),
            preferences.get('system_alerts', 1),
            preferences.get('marketing', 0),
            preferences.get('delay_notifications', 1),
            # Update values
            preferences.get('withdrawal_updates', 1),
            preferences.get('kyc_updates', 1),
            preferences.get('system_alerts', 1),
            preferences.get('marketing', 0),
            preferences.get('delay_notifications', 1)
        ))
        
        conn.commit()
        conn.close()
