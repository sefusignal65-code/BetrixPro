"""
BETRIX Enhanced Error Handling System
Provides actionable, context-rich error messages with self-help guidance
Addresses: Opaque error feedback, user confusion, support burden
"""

from typing import Dict, Optional, List
from datetime import datetime

class ErrorCategory:
    USER_INPUT = "user_input"
    PAYMENT_PROVIDER = "payment_provider"
    KYC_VERIFICATION = "kyc_verification"
    SYSTEM_ERROR = "system_error"
    RATE_LIMIT = "rate_limit"
    NETWORK = "network"
    THIRD_PARTY = "third_party"
    VALIDATION = "validation"

class EnhancedErrorHandler:
    """Provides actionable error messages with solutions"""
    
    def __init__(self, db):
        self.db = db
        self.init_error_tables()
    
    def init_error_tables(self):
        """Initialize error tracking tables"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS error_log (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER,
                error_code TEXT,
                error_category TEXT,
                error_message TEXT,
                context TEXT,
                timestamp TEXT,
                resolved INTEGER DEFAULT 0,
                resolution_time TEXT
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS error_analytics (
                error_code TEXT PRIMARY KEY,
                total_occurrences INTEGER DEFAULT 0,
                user_resolved INTEGER DEFAULT 0,
                support_required INTEGER DEFAULT 0,
                avg_resolution_time REAL,
                last_occurrence TEXT
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def get_error_details(self, error_code: str, context: Optional[Dict] = None) -> Dict:
        """Get detailed error information with actionable solutions"""
        
        error_catalog = {
            'PAYMENT_DECLINED': {
                'category': ErrorCategory.PAYMENT_PROVIDER,
                'title': '💳 Payment Declined',
                'message': 'Your payment was declined by the payment provider.',
                'causes': [
                    'Insufficient funds in your account',
                    'Card expired or invalid',
                    'Bank security hold',
                    'International transaction blocked'
                ],
                'solutions': [
                    '✅ Check your account balance',
                    '✅ Verify card details are correct',
                    '✅ Contact your bank to authorize the transaction',
                    '✅ Try a different payment method',
                    '✅ Use our alternative payment options (crypto, mobile money)'
                ],
                'contact_support': False,
                'severity': 'medium'
            },
            'KYC_DOCUMENTS_INVALID': {
                'category': ErrorCategory.KYC_VERIFICATION,
                'title': '📄 Document Verification Issue',
                'message': 'We couldn\'t verify your submitted documents.',
                'causes': [
                    'Document image is blurry or unclear',
                    'Document is expired',
                    'Document type not accepted',
                    'Information doesn\'t match account details'
                ],
                'solutions': [
                    '✅ Upload clear, high-resolution images',
                    '✅ Ensure documents are current (not expired)',
                    '✅ Check accepted document types in FAQ',
                    '✅ Verify all information matches your account',
                    '📞 Chat with support for specific guidance'
                ],
                'contact_support': True,
                'severity': 'high'
            },
            'WITHDRAWAL_LIMIT_EXCEEDED': {
                'category': ErrorCategory.VALIDATION,
                'title': '🚫 Withdrawal Limit Exceeded',
                'message': 'Your withdrawal request exceeds your current limit.',
                'causes': [
                    'Daily/weekly withdrawal limit reached',
                    'Account tier restrictions',
                    'Pending withdrawals count toward limit'
                ],
                'solutions': [
                    '✅ Wait for pending withdrawals to complete',
                    '✅ Check your account limits in Settings',
                    '✅ Upgrade account tier for higher limits',
                    '✅ Split into smaller withdrawal amounts',
                    f'📊 Current limit: {context.get("limit", "N/A") if context else "Check settings"}'
                ],
                'contact_support': False,
                'severity': 'low'
            },
            'RATE_LIMIT_EXCEEDED': {
                'category': ErrorCategory.RATE_LIMIT,
                'title': '⏸️ Too Many Requests',
                'message': 'You\'ve made too many requests. Please slow down.',
                'causes': [
                    'Multiple rapid transactions',
                    'Automated bot detected',
                    'API rate limit reached'
                ],
                'solutions': [
                    '✅ Wait 60 seconds and try again',
                    '✅ Avoid rapid repeated actions',
                    '⏱️ Retry after: {retry_after} seconds'
                ],
                'contact_support': False,
                'severity': 'low'
            },
            'THIRD_PARTY_TIMEOUT': {
                'category': ErrorCategory.THIRD_PARTY,
                'title': '⏱️ Service Temporarily Unavailable',
                'message': 'Our payment/verification partner is experiencing delays.',
                'causes': [
                    'Payment provider maintenance',
                    'KYC service temporary outage',
                    'Network connectivity issues'
                ],
                'solutions': [
                    '✅ Try again in 5-10 minutes',
                    '✅ Use alternative payment method',
                    '✅ Check system status at /status',
                    '🔔 We\'ll notify you when service is restored'
                ],
                'contact_support': False,
                'severity': 'medium'
            },
            'INSUFFICIENT_BALANCE': {
                'category': ErrorCategory.VALIDATION,
                'title': '💰 Insufficient Balance',
                'message': 'You don\'t have enough funds for this transaction.',
                'causes': [
                    'Requested amount exceeds available balance',
                    'Pending bets/transactions reduce available balance',
                    'Currency conversion miscalculation'
                ],
                'solutions': [
                    f'✅ Your balance: {context.get("balance", "N/A") if context else "Check wallet"}',
                    f'✅ Required: {context.get("required", "N/A") if context else "See transaction"}',
                    '✅ Deposit more funds',
                    '✅ Wait for pending transactions to settle',
                    '✅ Reduce transaction amount'
                ],
                'contact_support': False,
                'severity': 'low'
            },
            'ACCOUNT_VERIFICATION_REQUIRED': {
                'category': ErrorCategory.KYC_VERIFICATION,
                'title': '🔐 Account Verification Required',
                'message': 'Please complete account verification to continue.',
                'causes': [
                    'Regulatory compliance requirement',
                    'Transaction amount triggers verification',
                    'First withdrawal request'
                ],
                'solutions': [
                    '✅ Start verification now: /verify',
                    '✅ Upload ID and proof of address',
                    '✅ Typical verification time: 24-48 hours',
                    '✅ Track progress in real-time',
                    '📞 Need help? Contact support'
                ],
                'contact_support': True,
                'severity': 'high'
            },
            'SYSTEM_MAINTENANCE': {
                'category': ErrorCategory.SYSTEM_ERROR,
                'title': '🔧 System Maintenance',
                'message': 'This feature is temporarily unavailable for maintenance.',
                'causes': [
                    'Scheduled system upgrade',
                    'Emergency maintenance',
                    'Database optimization'
                ],
                'solutions': [
                    '✅ Check /status for maintenance schedule',
                    '✅ Estimated downtime: {downtime}',
                    '🔔 We\'ll notify you when service resumes',
                    '✅ Other features remain available'
                ],
                'contact_support': False,
                'severity': 'medium'
            },
            'GENERIC_ERROR': {
                'category': ErrorCategory.SYSTEM_ERROR,
                'title': '❌ Something Went Wrong',
                'message': 'An unexpected error occurred.',
                'causes': [
                    'Temporary system glitch',
                    'Network connectivity issue',
                    'Unexpected server error'
                ],
                'solutions': [
                    '✅ Try again in a few moments',
                    '✅ Refresh the page',
                    '✅ Check your internet connection',
                    '📞 If problem persists, contact support',
                    f'🆔 Error ID: {context.get("error_id", "N/A") if context else "See logs"}'
                ],
                'contact_support': True,
                'severity': 'high'
            }
        }
        
        error_info = error_catalog.get(error_code, error_catalog['GENERIC_ERROR'])
        
        if context:
            for key, value in context.items():
                for solution_idx, solution in enumerate(error_info['solutions']):
                    error_info['solutions'][solution_idx] = solution.format(**{key: value})
        
        return error_info
    
    def log_error(self, user_id: int, error_code: str, context: Optional[str] = None):
        """Log error occurrence for analytics"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        now = datetime.now().isoformat()
        error_info = self.get_error_details(error_code)
        
        cursor.execute('''
            INSERT INTO error_log 
            (user_id, error_code, error_category, error_message, context, timestamp)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (user_id, error_code, error_info['category'], error_info['message'], 
              context, now))
        
        cursor.execute('''
            INSERT INTO error_analytics (error_code, total_occurrences, last_occurrence)
            VALUES (?, 1, ?)
            ON CONFLICT(error_code) DO UPDATE SET
                total_occurrences = total_occurrences + 1,
                last_occurrence = ?
        ''', (error_code, now, now))
        
        conn.commit()
        conn.close()
    
    def format_error_message(self, error_code: str, context: Optional[Dict] = None) -> str:
        """Format user-friendly error message with solutions"""
        error = self.get_error_details(error_code, context)
        
        message = f"{error['title']}\n\n"
        message += f"{error['message']}\n\n"
        
        if error['causes']:
            message += "🔍 Possible causes:\n"
            for cause in error['causes'][:3]:
                message += f"  • {cause}\n"
            message += "\n"
        
        if error['solutions']:
            message += "💡 Solutions:\n"
            for solution in error['solutions']:
                message += f"{solution}\n"
            message += "\n"
        
        if error['contact_support']:
            message += "📞 Need help? Use /support to contact our team\n"
        
        return message
    
    def get_error_analytics(self) -> Dict:
        """Get error analytics dashboard"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT error_code, total_occurrences, user_resolved, support_required
            FROM error_analytics 
            ORDER BY total_occurrences DESC 
            LIMIT 10
        ''')
        
        analytics = {
            'top_errors': [],
            'total_errors': 0,
            'self_resolved': 0,
            'support_required': 0
        }
        
        for row in cursor.fetchall():
            analytics['top_errors'].append({
                'code': row[0],
                'count': row[1],
                'user_resolved': row[2],
                'support_required': row[3]
            })
            analytics['total_errors'] += row[1]
            analytics['self_resolved'] += row[2]
            analytics['support_required'] += row[3]
        
        conn.close()
        return analytics
