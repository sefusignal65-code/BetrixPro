import asyncio
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, CallbackQueryHandler, ContextTypes, filters
from src.config import TELEGRAM_BOT_TOKEN, PERSONAS, SUPPORTED_LANGUAGES, AFFILIATE_COMMISSION_RATE, ADMIN_IDS, ADMIN_USERNAME
from src.database import Database
from src.ai_service import AIService
from src.sports_service import SportsDataService
from src.admin_service import AdminService
from src.translations import get_text

class BetrixBot:
    def __init__(self):
        self.db = Database()
        self.ai = AIService()
        self.sports = SportsDataService()
        self.admin = AdminService(self.db)
        self.app = Application.builder().token(TELEGRAM_BOT_TOKEN).build()
        
        self.app.add_handler(CommandHandler("start", self.start_command))
        self.app.add_handler(CommandHandler("help", self.help_command))
        self.app.add_handler(CommandHandler("live", self.live_matches_command))
        self.app.add_handler(CommandHandler("upcoming", self.upcoming_matches_command))
        self.app.add_handler(CommandHandler("tips", self.betting_tips_command))
        self.app.add_handler(CommandHandler("analyze", self.analyze_command))
        self.app.add_handler(CommandHandler("persona", self.persona_command))
        self.app.add_handler(CommandHandler("language", self.language_command))
        self.app.add_handler(CommandHandler("referral", self.referral_command))
        self.app.add_handler(CommandHandler("stats", self.stats_command))
        self.app.add_handler(CommandHandler("settings", self.settings_command))
        
        self.app.add_handler(CommandHandler("admin_dashboard", self.admin_dashboard_command))
        self.app.add_handler(CommandHandler("admin_earnings", self.admin_earnings_command))
        self.app.add_handler(CommandHandler("admin_payout", self.admin_payout_command))
        
        self.app.add_handler(CallbackQueryHandler(self.button_callback))
        self.app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, self.handle_message))
    
    async def start_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        user = update.effective_user
        
        referred_by = None
        if context.args:
            referral_code = context.args[0]
            if referral_code.startswith("BETRIX"):
                try:
                    referred_by = int(referral_code.replace("BETRIX", ""))
                except ValueError:
                    pass
        
        user_data = self.db.get_user(user.id)
        if not user_data:
            self.db.create_user(user.id, user.username, referred_by)
            user_data = self.db.get_user(user.id)
        
        welcome_text = get_text(user_data['language'], 'welcome')
        await update.message.reply_text(welcome_text)
    
    async def help_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        user = update.effective_user
        user_data = self.db.get_user(user.id) or {'language': 'en'}
        
        help_text = get_text(user_data['language'], 'help')
        await update.message.reply_text(help_text)
    
    async def live_matches_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        user = update.effective_user
        user_data = self.db.get_user(user.id) or {'language': 'en', 'persona': 'casual'}
        
        matches = self.sports.get_live_matches()
        
        if not matches:
            no_matches_text = get_text(user_data['language'], 'no_live_matches')
            await update.message.reply_text(no_matches_text)
            return
        
        response = "⚡ LIVE MATCHES ⚡\n\n"
        for match in matches:
            response += f"{self.sports.format_match_info(match)}\n"
            response += f"💰 Odds: Home {match['odds']['home']} | Draw {match['odds']['draw']} | Away {match['odds']['away']}\n\n"
        
        await update.message.reply_text(response)
    
    async def upcoming_matches_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        user = update.effective_user
        user_data = self.db.get_user(user.id) or {'language': 'en'}
        
        matches = self.sports.get_upcoming_matches()
        
        response = "📅 UPCOMING MATCHES\n\n"
        for i, match in enumerate(matches[:5]):
            response += f"{self.sports.format_match_info(match)}\n"
            response += f"💰 Odds: {match['odds']['home']} / {match['odds']['draw']} / {match['odds']['away']}\n\n"
        
        await update.message.reply_text(response)
    
    async def betting_tips_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        user = update.effective_user
        user_data = self.db.get_user(user.id) or {'language': 'en', 'persona': 'casual'}
        
        tips = self.sports.get_betting_tips()
        
        response = f"🎯 AI BETTING TIPS {PERSONAS[user_data['persona']]['emoji']}\n\n"
        for tip in tips:
            response += f"⚽ {tip['match']}\n"
            response += f"💡 Tip: {tip['tip']} @ {tip['odds']}\n"
            response += f"📈 Confidence: {tip['confidence']}\n"
            response += f"📝 {tip['reasoning']}\n\n"
        
        await update.message.reply_text(response)
    
    async def analyze_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        user = update.effective_user
        user_data = self.db.get_user(user.id) or {'language': 'en', 'persona': 'expert'}
        
        matches = self.sports.get_upcoming_matches()
        if matches:
            match = matches[0]
            analysis = self.ai.analyze_match(match, user_data['persona'], user_data['language'])
            await update.message.reply_text(f"🔍 AI ANALYSIS\n\n{self.sports.format_match_info(match)}\n\n{analysis}")
        else:
            await update.message.reply_text("No matches available for analysis right now.")
    
    async def persona_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        user = update.effective_user
        user_data = self.db.get_user(user.id) or {'language': 'en'}
        
        keyboard = [
            [InlineKeyboardButton("😎 Casual", callback_data="persona_casual")],
            [InlineKeyboardButton("📊 Expert", callback_data="persona_expert")],
            [InlineKeyboardButton("🚀 Meme Lord", callback_data="persona_meme")]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        text = get_text(user_data['language'], 'choose_persona')
        await update.message.reply_text(text, reply_markup=reply_markup)
    
    async def language_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        user = update.effective_user
        user_data = self.db.get_user(user.id) or {'language': 'en'}
        
        keyboard = [
            [InlineKeyboardButton("🇬🇧 English", callback_data="lang_en")],
            [InlineKeyboardButton("🇪🇸 Español", callback_data="lang_es")],
            [InlineKeyboardButton("🇵🇹 Português", callback_data="lang_pt")],
            [InlineKeyboardButton("🇫🇷 Français", callback_data="lang_fr")]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        text = get_text(user_data['language'], 'choose_language')
        await update.message.reply_text(text, reply_markup=reply_markup)
    
    async def referral_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        user = update.effective_user
        user_data = self.db.get_user(user.id)
        
        if not user_data:
            self.db.create_user(user.id, user.username)
            user_data = self.db.get_user(user.id)
        
        bot_info = await context.bot.get_me()
        text = get_text(
            user_data['language'], 
            'referral_code',
            code=user_data['referral_code'],
            rate=int(AFFILIATE_COMMISSION_RATE * 100),
            bot_username=bot_info.username
        )
        await update.message.reply_text(text)
    
    async def stats_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        user = update.effective_user
        user_data = self.db.get_user(user.id) or {'language': 'en'}
        
        stats = self.db.get_user_stats(user.id)
        
        text = get_text(
            user_data['language'],
            'stats',
            total_bets=stats['total_bets'],
            wins=stats['wins'],
            losses=stats['losses'],
            referrals=stats['total_referrals'],
            commission=stats['total_commission']
        )
        await update.message.reply_text(text)
    
    async def settings_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        user = update.effective_user
        user_data = self.db.get_user(user.id) or {'language': 'en', 'persona': 'casual', 'tier': 'basic'}
        
        persona_name = PERSONAS[user_data['persona']]['name']
        lang_name = SUPPORTED_LANGUAGES[user_data['language']]
        
        text = f"""⚙️ YOUR SETTINGS\n
👤 Persona: {persona_name} {PERSONAS[user_data['persona']]['emoji']}
🌍 Language: {lang_name}
💎 Tier: {user_data['tier'].upper()}

Use /persona to change personality
Use /language to change language"""
        
        await update.message.reply_text(text)
    
    async def button_callback(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        query = update.callback_query
        await query.answer()
        
        user = update.effective_user
        user_data = self.db.get_user(user.id) or {'language': 'en'}
        
        if query.data.startswith("persona_"):
            persona = query.data.replace("persona_", "")
            self.db.update_user_settings(user.id, persona=persona)
            text = get_text(
                user_data['language'],
                'persona_changed',
                persona=PERSONAS[persona]['name'],
                emoji=PERSONAS[persona]['emoji']
            )
            await query.edit_message_text(text)
        
        elif query.data.startswith("lang_"):
            lang = query.data.replace("lang_", "")
            self.db.update_user_settings(user.id, language=lang)
            text = get_text(lang, 'language_changed', language=SUPPORTED_LANGUAGES[lang])
            await query.edit_message_text(text)
        
        elif query.data == "confirm_payout":
            if self.is_admin(user):
                payout_info = self.admin.trigger_payout(user.username or user.first_name)
                success_text = self.admin.get_payout_success_text(payout_info)
                await query.edit_message_text(success_text)
            else:
                await query.answer("Access denied.", show_alert=True)
        
        elif query.data == "cancel_payout":
            await query.edit_message_text("❌ Payout cancelled.")
            await query.answer("Payout cancelled")
    
    def is_admin(self, user):
        if ADMIN_IDS and user.id in ADMIN_IDS:
            return True
        if ADMIN_USERNAME and user.username == ADMIN_USERNAME:
            return True
        return False
    
    async def admin_dashboard_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        user = update.effective_user
        
        if not self.is_admin(user):
            await update.message.reply_text("❌ Access denied. Admin only.")
            return
        
        dashboard = self.admin.get_admin_dashboard()
        await update.message.reply_text(dashboard)
    
    async def admin_earnings_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        user = update.effective_user
        
        if not self.is_admin(user):
            await update.message.reply_text("❌ Access denied. Admin only.")
            return
        
        earnings_report = self.admin.get_earnings_report()
        await update.message.reply_text(earnings_report)
    
    async def admin_payout_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        user = update.effective_user
        
        if not self.is_admin(user):
            await update.message.reply_text("❌ Access denied. Admin only.")
            return
        
        keyboard = InlineKeyboardMarkup([
            [
                InlineKeyboardButton("✅ Confirm Payout", callback_data="confirm_payout"),
                InlineKeyboardButton("❌ Cancel", callback_data="cancel_payout")
            ]
        ])
        
        confirmation_text = self.admin.get_payout_confirmation_text()
        await update.message.reply_text(confirmation_text, reply_markup=keyboard)
    
    async def handle_message(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        user = update.effective_user
        user_data = self.db.get_user(user.id) or {'language': 'en', 'persona': 'casual'}
        
        message_text = update.message.text
        
        response = self.ai.get_response(
            message_text,
            persona=user_data['persona'],
            language=user_data['language']
        )
        
        await update.message.reply_text(response)
    
    def run(self):
        print("🚀 BETRIX Bot is starting...")
        print(f"🤖 Bot running with persona support and AI integration")
        try:
            self.app.run_polling(
                allowed_updates=Update.ALL_TYPES,
                drop_pending_updates=True,
                close_loop=False
            )
        except Exception as e:
            print(f"❌ Bot error: {e}")
            print("⚠️  If you see 'Conflict' error, make sure:")
            print("   1. Only one bot instance is running")
            print("   2. Stop any other instances using the same token")
            print("   3. Wait 30 seconds before restarting")
            raise

if __name__ == "__main__":
    bot = BetrixBot()
    bot.run()
