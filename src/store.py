import os
import json
from datetime import datetime
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ContextTypes

class BetrixStore:
    """BETRIX Marketplace - Premium betting products and services"""
    
    def __init__(self, db):
        self.db = db
        self.products = self._init_products()
    
    def _init_products(self):
        """Initialize product catalog"""
        return {
            "vip_tips": {
                "id": "vip_tips",
                "name": "🎯 VIP Daily Tips",
                "description": "Curated daily betting tips from our expert AI system. 85%+ win rate.",
                "price": 9.99,
                "category": "tips",
                "emoji": "🎯",
                "features": [
                    "✅ 3-5 daily premium tips",
                    "✅ 85%+ historical win rate",
                    "✅ Detailed match analysis",
                    "✅ Risk assessment for each pick",
                    "✅ Live updates and notifications"
                ],
                "delivery": "instant"
            },
            "vip_weekly": {
                "id": "vip_weekly",
                "name": "📅 VIP Weekly Package",
                "description": "Full week of premium tips with guaranteed profit strategy.",
                "price": 49.99,
                "category": "tips",
                "emoji": "📅",
                "features": [
                    "✅ 20-30 premium tips per week",
                    "✅ Daily strategy sessions",
                    "✅ WhatsApp/Telegram support",
                    "✅ Money-back guarantee",
                    "✅ Access to VIP group"
                ],
                "delivery": "instant"
            },
            "analysis_pack": {
                "id": "analysis_pack",
                "name": "📊 Deep Analysis Pack",
                "description": "Comprehensive match analysis for major leagues (EPL, La Liga, Serie A).",
                "price": 14.99,
                "category": "analysis",
                "emoji": "📊",
                "features": [
                    "✅ 10 detailed match analyses",
                    "✅ Team statistics & trends",
                    "✅ Head-to-head comparisons",
                    "✅ Injury & lineup reports",
                    "✅ PDF download"
                ],
                "delivery": "instant"
            },
            "ai_model": {
                "id": "ai_model",
                "name": "🔮 AI Prediction Model",
                "description": "Lifetime access to our proprietary AI betting prediction system.",
                "price": 99.99,
                "category": "premium",
                "emoji": "🔮",
                "features": [
                    "✅ Lifetime model access",
                    "✅ Real-time predictions",
                    "✅ 30+ sports covered",
                    "✅ API access included",
                    "✅ Weekly model updates"
                ],
                "delivery": "24h_setup"
            },
            "strategy_guide": {
                "id": "strategy_guide",
                "name": "📚 Betting Mastery Guide",
                "description": "Complete guide to profitable sports betting from beginner to expert.",
                "price": 19.99,
                "category": "education",
                "emoji": "📚",
                "features": [
                    "✅ 150+ page PDF guide",
                    "✅ Bankroll management",
                    "✅ Value betting strategies",
                    "✅ Psychology of betting",
                    "✅ Bonus: Excel calculator"
                ],
                "delivery": "instant"
            },
            "premium_monthly": {
                "id": "premium_monthly",
                "name": "⭐ Premium Subscription",
                "description": "Monthly premium access to all BETRIX features.",
                "price": 29.99,
                "category": "subscription",
                "emoji": "⭐",
                "features": [
                    "✅ Unlimited AI tips",
                    "✅ Advanced analysis",
                    "✅ Priority support",
                    "✅ Exclusive strategies",
                    "✅ 20% affiliate bonus"
                ],
                "delivery": "instant"
            },
            "vvip_monthly": {
                "id": "vvip_monthly",
                "name": "👑 VVIP Elite",
                "description": "The ultimate betting experience with personal consulting.",
                "price": 99.99,
                "category": "subscription",
                "emoji": "👑",
                "features": [
                    "✅ Personal betting consultant",
                    "✅ Custom AI strategies",
                    "✅ VIP group access",
                    "✅ Early feature access",
                    "✅ 50% affiliate bonus",
                    "✅ Monthly expert webinars"
                ],
                "delivery": "instant"
            },
            "fixed_matches": {
                "id": "fixed_matches",
                "name": "🔥 Fixed Matches VIP",
                "description": "Exclusive access to pre-arranged fixed matches with 100% winning guarantee. Our insider network delivers.",
                "price": 499.99,
                "category": "premium",
                "emoji": "🔥",
                "features": [
                    "✅ 100% WINNING GUARANTEE",
                    "✅ Direct insider information",
                    "✅ Pre-arranged match results",
                    "✅ 3-5 fixed matches per week",
                    "✅ Odds: 5.0 - 15.0 average",
                    "✅ Full refund if match doesn't come through",
                    "✅ Proof of past wins provided",
                    "✅ VIP support 24/7",
                    "✅ Anonymous betting guidance",
                    "✅ Risk-free profit guaranteed"
                ],
                "delivery": "instant"
            }
        }
    
    async def show_store_menu(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Display main store menu"""
        keyboard = [
            [
                InlineKeyboardButton("🎯 Tips & Predictions", callback_data="store_cat_tips"),
                InlineKeyboardButton("📊 Analysis", callback_data="store_cat_analysis")
            ],
            [
                InlineKeyboardButton("👑 Subscriptions", callback_data="store_cat_subscription"),
                InlineKeyboardButton("📚 Education", callback_data="store_cat_education")
            ],
            [
                InlineKeyboardButton("🔮 Premium Tools", callback_data="store_cat_premium"),
                InlineKeyboardButton("🛒 My Orders", callback_data="store_orders")
            ],
            [InlineKeyboardButton("❌ Close", callback_data="store_close")]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        message = """🏪 **BETRIX MARKETPLACE**

Welcome to the premium betting products store!

Browse our categories:
🎯 **Tips & Predictions** - Daily VIP picks
📊 **Analysis** - Deep match breakdowns  
👑 **Subscriptions** - Premium access
📚 **Education** - Master betting strategies
🔮 **Premium Tools** - AI models & fixed matches

🔥 **NEW:** Fixed Matches VIP - 100% Guaranteed Wins!

💳 **Payment Options:**
• Credit/Debit Cards (Global)
• Mobile Money (Africa)
• PIX (Brazil) • OXXO (Mexico)
• Alipay/WeChat (China) • UPI (India)
• Crypto (BTC, ETH, USDT, USDC, BNB)

✨ All purchases are instant delivery!
"""
        
        if update.callback_query:
            await update.callback_query.edit_message_text(
                text=message,
                reply_markup=reply_markup,
                parse_mode='Markdown'
            )
        else:
            await update.message.reply_text(
                text=message,
                reply_markup=reply_markup,
                parse_mode='Markdown'
            )
    
    async def show_category(self, update: Update, context: ContextTypes.DEFAULT_TYPE, category: str):
        """Display products in a category"""
        query = update.callback_query
        await query.answer()
        
        category_map = {
            "tips": ("🎯 Tips & Predictions", ["vip_tips", "vip_weekly"]),
            "analysis": ("📊 Analysis Packs", ["analysis_pack"]),
            "subscription": ("👑 Subscriptions", ["premium_monthly", "vvip_monthly"]),
            "education": ("📚 Education", ["strategy_guide"]),
            "premium": ("🔮 Premium Tools", ["ai_model", "fixed_matches"])
        }
        
        if category not in category_map:
            return
        
        cat_name, product_ids = category_map[category]
        
        keyboard = []
        for prod_id in product_ids:
            product = self.products.get(prod_id)
            if product:
                keyboard.append([
                    InlineKeyboardButton(
                        f"{product['emoji']} {product['name']} - ${product['price']:.2f}",
                        callback_data=f"store_product_{prod_id}"
                    )
                ])
        
        keyboard.append([InlineKeyboardButton("⬅️ Back to Store", callback_data="store_menu")])
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        message = f"**{cat_name}**\n\nSelect a product to view details:"
        
        await query.edit_message_text(
            text=message,
            reply_markup=reply_markup,
            parse_mode='Markdown'
        )
    
    async def show_product(self, update: Update, context: ContextTypes.DEFAULT_TYPE, product_id: str):
        """Display product details"""
        query = update.callback_query
        await query.answer()
        
        product = self.products.get(product_id)
        if not product:
            await query.edit_message_text("Product not found.")
            return
        
        # Build product details message
        message = f"""**{product['emoji']} {product['name']}**

{product['description']}

💰 **Price:** ${product['price']:.2f}

**Features:**
"""
        for feature in product['features']:
            message += f"{feature}\n"
        
        message += f"\n📦 **Delivery:** {product['delivery'].replace('_', ' ').title()}"
        
        # Build keyboard
        keyboard = [
            [InlineKeyboardButton(f"💳 Buy Now - ${product['price']:.2f}", callback_data=f"store_buy_{product_id}")],
            [InlineKeyboardButton("⬅️ Back", callback_data=f"store_cat_{product['category']}")]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await query.edit_message_text(
            text=message,
            reply_markup=reply_markup,
            parse_mode='Markdown'
        )
    
    async def initiate_purchase(self, update: Update, context: ContextTypes.DEFAULT_TYPE, product_id: str):
        """Start purchase flow with payment method selection"""
        query = update.callback_query
        await query.answer()
        
        user = update.effective_user
        product = self.products.get(product_id)
        
        if not product:
            await query.edit_message_text("Product not found.")
            return
        
        # Get user country for payment methods
        user_data = self.db.get_user(user.id) or {'country_code': 'US'}
        country_code = user_data.get('country_code', 'US')
        
        message = f"""🛒 **CHECKOUT**

**Product:** {product['name']}
💰 **Price:** ${product['price']:.2f}

**Select Payment Method:**
"""
        
        # Build comprehensive payment method keyboard
        keyboard = []
        
        # Global card payments (always available)
        keyboard.append([InlineKeyboardButton("💳 Credit/Debit Card (Global)", callback_data=f"store_pay_{product_id}_card")])
        
        # Regional payment methods based on country
        if country_code in ['NG', 'KE', 'GH', 'ZA', 'TZ', 'UG', 'RW']:
            keyboard.append([InlineKeyboardButton("📱 Mobile Money (M-Pesa, MTN)", callback_data=f"store_pay_{product_id}_momo")])
        elif country_code == 'BR':
            keyboard.append([InlineKeyboardButton("🇧🇷 PIX (Instant)", callback_data=f"store_pay_{product_id}_pix")])
        elif country_code == 'MX':
            keyboard.append([InlineKeyboardButton("🏪 OXXO (Cash)", callback_data=f"store_pay_{product_id}_oxxo")])
        elif country_code == 'IN':
            keyboard.append([InlineKeyboardButton("🇮🇳 UPI (PhonePe, GPay)", callback_data=f"store_pay_{product_id}_upi")])
        elif country_code in ['CN', 'HK', 'TW', 'SG']:
            keyboard.append([InlineKeyboardButton("🇨🇳 Alipay", callback_data=f"store_pay_{product_id}_alipay")])
        
        # Cryptocurrency options (always available)
        keyboard.append([
            InlineKeyboardButton("₿ Bitcoin", callback_data=f"store_pay_{product_id}_btc"),
            InlineKeyboardButton("Ξ Ethereum", callback_data=f"store_pay_{product_id}_eth")
        ])
        keyboard.append([
            InlineKeyboardButton("₮ USDT", callback_data=f"store_pay_{product_id}_usdt"),
            InlineKeyboardButton("💎 USDC", callback_data=f"store_pay_{product_id}_usdc")
        ])
        keyboard.append([InlineKeyboardButton("🪙 BNB", callback_data=f"store_pay_{product_id}_bnb")])
        
        # Back button
        keyboard.append([InlineKeyboardButton("⬅️ Back", callback_data=f"store_product_{product_id}")])
        
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await query.edit_message_text(
            text=message,
            reply_markup=reply_markup,
            parse_mode='Markdown'
        )
    
    async def show_orders(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Display user's order history"""
        query = update.callback_query
        await query.answer()
        
        user = update.effective_user
        
        # TODO: Implement order history from database
        message = """📦 **MY ORDERS**

You haven't made any purchases yet.

Browse the store to find premium betting products!
"""
        
        keyboard = [
            [InlineKeyboardButton("🏪 Back to Store", callback_data="store_menu")]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await query.edit_message_text(
            text=message,
            reply_markup=reply_markup,
            parse_mode='Markdown'
        )
    
    def get_product_by_id(self, product_id: str):
        """Get product details by ID"""
        return self.products.get(product_id)
