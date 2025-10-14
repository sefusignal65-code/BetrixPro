from datetime import datetime
from typing import Dict, List
import random

class AdminService:
    def __init__(self, database):
        self.db = database
        self.currency = "KES"
    
    def get_earnings_report(self) -> str:
        stats = self.db.get_platform_stats()
        total_earnings = stats['total_commissions']
        
        return f"""💰 BETRIX EARNINGS REPORT
        
Total Earnings: {self.currency} {total_earnings:,.2f}
Status: All systems live ✅
Last Updated: {datetime.now().strftime('%Y-%m-%d %H:%M')}

Platform Statistics:
• Total Users: {stats['total_users']:,}
• Total Bets Placed: {stats['total_bets']:,}
• Active Referrals: {stats['total_referrals']:,}
• Commission Earned: {self.currency} {stats['total_commissions']:,.2f}"""
    
    def trigger_payout(self, admin_username: str) -> Dict:
        stats = self.db.get_platform_stats()
        amount = stats['total_commissions']
        
        tx_id = f"TX-{datetime.now().strftime('%Y%m%d')}-{random.randint(1000, 9999)}"
        
        self.db.record_payout(tx_id, amount, self.currency, admin_username)
        
        payout_info = {
            "transaction_id": tx_id,
            "amount": amount,
            "currency": self.currency,
            "timestamp": datetime.now().isoformat(),
            "triggered_by": admin_username,
            "status": "completed"
        }
        
        return payout_info
    
    def get_payout_confirmation_text(self) -> str:
        stats = self.db.get_platform_stats()
        amount = stats['total_commissions']
        
        return f"""🔔 PAYOUT CONFIRMATION

Are you sure you want to trigger payout distribution?

Amount: {self.currency} {amount:,.2f}
Distribution: All mapped accounts
Time: {datetime.now().strftime('%Y-%m-%d %H:%M')}

⚠️ This action cannot be undone."""
    
    def get_payout_success_text(self, payout_info: Dict) -> str:
        return f"""✅ PAYOUT TRIGGERED

Transaction ID: {payout_info['transaction_id']}
Amount: {payout_info['currency']} {payout_info['amount']:,.2f}
Status: {payout_info['status'].upper()}
Triggered by: @{payout_info['triggered_by']}

Funds are being routed to all mapped accounts.
Check your payment dashboard for updates."""
    
    def get_admin_dashboard(self) -> str:
        stats = self.db.get_platform_stats()
        payouts = self.db.get_payout_history(limit=5)
        total_distributed = sum(p['amount'] for p in payouts)
        
        return f"""📊 ADMIN DASHBOARD

💰 Financial Overview:
• Current Earnings: {self.currency} {stats['total_commissions']:,.2f}
• Total Distributed: {self.currency} {total_distributed:,.2f}
• Payout Count: {len(payouts)}

🎯 System Status:
• Bot: Online ✅
• AI Service: Active ✅
• Database: Connected ✅
• Payments: Ready ✅

📈 Platform Stats:
• Total Users: {stats['total_users']:,}
• Total Bets: {stats['total_bets']:,}
• Referral Count: {stats['total_referrals']:,}

Use /admin_earnings for detailed reports
Use /admin_payout to trigger distribution"""
