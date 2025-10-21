"""
BETRIX FAQ and Self-Help Documentation System
Comprehensive help articles and troubleshooting guides
Addresses: Support burden, user confusion, lack of information
"""

from typing import Dict, List, Optional

class FAQSystem:
    """Comprehensive FAQ and self-help documentation"""
    
    def __init__(self):
        self.categories = self._init_faq_categories()
        self.articles = self._init_articles()
    
    def _init_faq_categories(self) -> Dict:
        """Define FAQ categories"""
        return {
            'withdrawals': {
                'emoji': '💰',
                'name': 'Withdrawals & Payouts',
                'description': 'Learn about withdrawal processes, limits, and timing'
            },
            'kyc': {
                'emoji': '📄',
                'name': 'Identity Verification (KYC)',
                'description': 'Document requirements and verification process'
            },
            'payments': {
                'emoji': '💳',
                'name': 'Deposits & Payments',
                'description': 'Payment methods, limits, and troubleshooting'
            },
            'account': {
                'emoji': '👤',
                'name': 'Account Management',
                'description': 'Account settings, security, and preferences'
            },
            'technical': {
                'emoji': '🔧',
                'name': 'Technical Issues',
                'description': 'App problems, errors, and connectivity'
            },
            'betting': {
                'emoji': '⚽',
                'name': 'Betting & Tips',
                'description': 'How to use betting features and AI tips'
            }
        }
    
    def _init_articles(self) -> Dict:
        """Initialize help articles"""
        return {
            'withdrawal_time': {
                'category': 'withdrawals',
                'question': 'How long does a withdrawal take?',
                'answer': (
                    "**Typical Withdrawal Timeline:**\n\n"
                    "⏱️ **E-wallets:** 0-24 hours\n"
                    "⏱️ **Crypto:** 15 minutes - 2 hours\n"
                    "⏱️ **Bank Transfer:** 2-5 business days\n"
                    "⏱️ **Mobile Money:** 0-48 hours\n\n"
                    "**Processing Steps:**\n"
                    "1. 🔒 Security verification (instant)\n"
                    "2. 🏦 Payment processing (varies by method)\n"
                    "3. ✅ Compliance check (automated)\n"
                    "4. 💸 Transfer to your account\n\n"
                    "💡 **Track your withdrawal:** Use /withdrawals for real-time updates"
                ),
                'keywords': ['withdrawal', 'payout', 'time', 'how long', 'when']
            },
            'withdrawal_limits': {
                'category': 'withdrawals',
                'question': 'What are the withdrawal limits?',
                'answer': (
                    "**Withdrawal Limits by Account Tier:**\n\n"
                    "🥉 **Basic Account:**\n"
                    "   • Min: $10\n"
                    "   • Max: $1,000/day\n"
                    "   • Max: $5,000/month\n\n"
                    "🥈 **Silver Account (KYC Verified):**\n"
                    "   • Min: $10\n"
                    "   • Max: $5,000/day\n"
                    "   • Max: $20,000/month\n\n"
                    "🥇 **Gold Account (VIP):**\n"
                    "   • Min: $10\n"
                    "   • Max: $25,000/day\n"
                    "   • Unlimited monthly\n\n"
                    "💡 **Upgrade your account:** Complete KYC to increase limits (/verify)"
                ),
                'keywords': ['limit', 'maximum', 'minimum', 'withdrawal', 'how much']
            },
            'kyc_documents': {
                'category': 'kyc',
                'question': 'What documents do I need for verification?',
                'answer': (
                    "**Required Documents:**\n\n"
                    "📋 **1. Proof of Identity (one of):**\n"
                    "   • Government-issued ID\n"
                    "   • Passport\n"
                    "   • Driver's license\n\n"
                    "📋 **2. Proof of Address (one of):**\n"
                    "   • Utility bill (last 3 months)\n"
                    "   • Bank statement (last 3 months)\n"
                    "   • Government-issued document\n\n"
                    "📋 **3. Optional: Selfie**\n"
                    "   • Holding your ID (for enhanced security)\n\n"
                    "✅ **Document Requirements:**\n"
                    "   • Clear, high-resolution images\n"
                    "   • All corners visible\n"
                    "   • No glare or shadows\n"
                    "   • Information clearly readable\n"
                    "   • Documents must be current (not expired)\n\n"
                    "💡 **Start verification:** Use /verify command"
                ),
                'keywords': ['kyc', 'documents', 'verification', 'id', 'proof', 'identity']
            },
            'kyc_time': {
                'category': 'kyc',
                'question': 'How long does KYC verification take?',
                'answer': (
                    "**KYC Processing Timeline:**\n\n"
                    "⚡ **Automated Check:** 2-4 hours\n"
                    "👤 **Manual Review:** 24-48 hours\n\n"
                    "**Process Steps:**\n"
                    "1. 📄 Document upload (instant)\n"
                    "2. 🤖 Automated verification (2-4 hours)\n"
                    "3. 👤 Manual review if needed (24-48 hours)\n"
                    "4. ✅ Approval notification\n\n"
                    "**Why might it take longer?**\n"
                    "   • High volume of requests\n"
                    "   • Document quality issues\n"
                    "   • Additional verification needed\n"
                    "   • Information mismatch\n\n"
                    "💡 **Track status:** Use /verify for real-time progress updates"
                ),
                'keywords': ['kyc', 'verification', 'time', 'how long', 'pending']
            },
            'payment_methods': {
                'category': 'payments',
                'question': 'What payment methods do you accept?',
                'answer': (
                    "**Available Payment Methods:**\n\n"
                    "💳 **Cards:** Visa, Mastercard, Amex\n"
                    "🏦 **Bank Transfer:** Local & international\n"
                    "📱 **Mobile Money:**\n"
                    "   • M-Pesa\n"
                    "   • MTN Mobile Money\n"
                    "   • Airtel Money\n"
                    "💰 **Crypto:** BTC, ETH, USDT (300+ supported)\n"
                    "🌍 **Regional:**\n"
                    "   • PIX (Brazil)\n"
                    "   • Alipay, WeChat Pay (China)\n"
                    "   • UPI (India)\n"
                    "   • OXXO (Mexico)\n\n"
                    "💡 **See all options:** Use /deposit command"
                ),
                'keywords': ['payment', 'deposit', 'methods', 'accept', 'pay']
            },
            'payment_failed': {
                'category': 'payments',
                'question': 'Why did my payment fail?',
                'answer': (
                    "**Common Payment Issues:**\n\n"
                    "❌ **Declined Card:**\n"
                    "   • Insufficient funds\n"
                    "   • Expired card\n"
                    "   • Bank security hold\n"
                    "   ✅ Solution: Check with your bank\n\n"
                    "❌ **Transaction Timeout:**\n"
                    "   • Slow internet connection\n"
                    "   • Payment provider issues\n"
                    "   ✅ Solution: Try again or use different method\n\n"
                    "❌ **International Block:**\n"
                    "   • Bank blocks foreign transactions\n"
                    "   ✅ Solution: Contact bank or use alternative method\n\n"
                    "💡 **Still having issues?** Contact support: /support"
                ),
                'keywords': ['payment', 'failed', 'declined', 'error', 'problem']
            },
            'account_security': {
                'category': 'account',
                'question': 'How do I keep my account secure?',
                'answer': (
                    "**Security Best Practices:**\n\n"
                    "🔐 **Enable 2FA:**\n"
                    "   • Use authenticator app\n"
                    "   • Never share 2FA codes\n\n"
                    "🔑 **Strong Password:**\n"
                    "   • 12+ characters\n"
                    "   • Mix of letters, numbers, symbols\n"
                    "   • Unique to BETRIX\n\n"
                    "✅ **Additional Tips:**\n"
                    "   • Never share your password\n"
                    "   • Log out on shared devices\n"
                    "   • Verify URL (official site only)\n"
                    "   • Enable withdrawal confirmations\n"
                    "   • Review account activity regularly\n\n"
                    "⚠️ **Suspicious activity?** Contact us immediately: /support"
                ),
                'keywords': ['security', 'safe', 'protect', 'hack', '2fa']
            },
            'error_messages': {
                'category': 'technical',
                'question': 'What do error messages mean?',
                'answer': (
                    "**Common Error Messages:**\n\n"
                    "❌ **\"Insufficient Balance\"**\n"
                    "   → You don't have enough funds\n"
                    "   ✅ Deposit more or reduce amount\n\n"
                    "❌ **\"Rate Limit Exceeded\"**\n"
                    "   → Too many requests too fast\n"
                    "   ✅ Wait 60 seconds and try again\n\n"
                    "❌ **\"Verification Required\"**\n"
                    "   → KYC needed for this action\n"
                    "   ✅ Complete verification: /verify\n\n"
                    "❌ **\"Service Temporarily Unavailable\"**\n"
                    "   → Provider maintenance\n"
                    "   ✅ Try alternative method or wait\n\n"
                    "💡 **All errors have solutions!** Each error message includes specific steps to fix it."
                ),
                'keywords': ['error', 'message', 'problem', 'issue', 'failed']
            },
            'betting_tips': {
                'category': 'betting',
                'question': 'How do I use AI betting tips?',
                'answer': (
                    "**Using AI Betting Tips:**\n\n"
                    "💡 **Access Tips:**\n"
                    "   1. Use /tips command\n"
                    "   2. Browse by sport or league\n"
                    "   3. View AI analysis and predictions\n\n"
                    "🤖 **AI Personas:**\n"
                    "   • **Casual:** Fun, simple explanations\n"
                    "   • **Expert:** Deep analysis, statistics\n"
                    "   • **Meme Lord:** Entertaining insights\n\n"
                    "📊 **Tip Information:**\n"
                    "   • Confidence score (0-100%)\n"
                    "   • Risk level (Low/Medium/High)\n"
                    "   • Key statistics\n"
                    "   • Recent form analysis\n\n"
                    "💡 **Change persona:** Use /settings → AI Persona"
                ),
                'keywords': ['tips', 'ai', 'betting', 'predictions', 'how to']
            }
        }
    
    def search_faq(self, query: str) -> List[Dict]:
        """Search FAQ articles"""
        query_lower = query.lower()
        results = []
        
        for article_id, article in self.articles.items():
            keywords = article.get('keywords', [])
            
            # Check if query matches keywords or question
            match_score = 0
            for keyword in keywords:
                if keyword in query_lower:
                    match_score += 1
            
            if query_lower in article['question'].lower():
                match_score += 3
            
            if match_score > 0:
                results.append({
                    'id': article_id,
                    'score': match_score,
                    'category': article['category'],
                    'question': article['question'],
                    'answer': article['answer']
                })
        
        # Sort by relevance
        results.sort(key=lambda x: x['score'], reverse=True)
        return results[:5]
    
    def get_article(self, article_id: str) -> Optional[Dict]:
        """Get specific FAQ article"""
        return self.articles.get(article_id)
    
    def get_category_articles(self, category: str) -> List[Dict]:
        """Get all articles in a category"""
        return [
            {
                'id': article_id,
                'question': article['question'],
                'answer': article['answer']
            }
            for article_id, article in self.articles.items()
            if article['category'] == category
        ]
    
    def format_faq_menu(self) -> str:
        """Format FAQ categories menu"""
        message = "📚 **Help Center - Choose a Topic:**\n\n"
        
        for cat_id, category in self.categories.items():
            emoji = category['emoji']
            name = category['name']
            desc = category['description']
            message += f"{emoji} **{name}**\n   {desc}\n\n"
        
        message += "💡 **Quick search:** Type /faq followed by your question\n"
        message += "   Example: /faq withdrawal time"
        
        return message
    
    def format_article(self, article_id: str) -> str:
        """Format FAQ article for display"""
        article = self.get_article(article_id)
        
        if not article:
            return "❌ Article not found"
        
        category = self.categories[article['category']]
        
        message = f"{category['emoji']} **{article['question']}**\n\n"
        message += article['answer']
        message += "\n\n📞 **Still need help?** Contact support: /support"
        
        return message
