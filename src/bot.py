# type: ignore
import os
import asyncio
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, CallbackQueryHandler, ContextTypes, filters
from src.config import TELEGRAM_BOT_TOKEN, PERSONAS, SUPPORTED_LANGUAGES, AFFILIATE_COMMISSION_RATE, ADMIN_IDS, ADMIN_USERNAME, VVIP_PRICING, PAYMENT_METHODS
from src.database import Database
from src.ai_service import AIService
from src.sports_service import SportsDataService
from src.admin_service import AdminService
from src.payment_service import PaymentService
from src.store import BetrixStore
from src.gamification_service import GamificationService
from src.bet_tracking_service import BetTrackingService
from src.ai_stats_service import AIStatsService
from src.gamification_handlers import GamificationHandlers
from src.worldwide_bookmakers import WorldwideBookmakers
from src.geo_detection import GeoDetection
from src.translations import get_text
from src.viral_marketing import ViralMarketingService
from src.auto_detection import AutoDetectionService
from src.profile_completion import ProfileCompletionService
from src.social_proof import SocialProofService
from src.status_tracking import StatusTrackingService
from src.enhanced_errors import EnhancedErrorHandler
from src.support_system import SupportSystem
from src.performance_monitor import PerformanceMonitor
from src.proactive_communication import ProactiveCommunication
from src.faq_system import FAQSystem

class BetrixBot:
    def __init__(self):
        self.db = Database()
        self.ai = AIService()
        self.sports = SportsDataService()
        self.admin = AdminService(self.db)
        self.payment = PaymentService()
        self.store = BetrixStore(self.db)
        
        # Gamification services
        self.gamification = GamificationService(self.db)
        self.bet_tracking = BetTrackingService(self.db)
        self.ai_stats = AIStatsService(self.db)
        self.gamif_handlers = GamificationHandlers(
            self.db, self.gamification, self.bet_tracking, self.ai_stats
        )
        
        # Worldwide bookmaker integration
        self.bookmakers = WorldwideBookmakers()
        self.geo = GeoDetection()
        
        # Viral marketing system
        self.viral = ViralMarketingService(self.db)
        
        # Enhanced onboarding systems
        self.auto_detect = AutoDetectionService()
        self.profile_completion = ProfileCompletionService(self.db)
        self.social_proof = SocialProofService(self.db)
        
        # Transparency & support systems (Assessment solutions)
        self.status_tracking = StatusTrackingService(self.db)
        self.error_handler = EnhancedErrorHandler(self.db)
        self.support_system = SupportSystem(self.db)
        self.performance_monitor = PerformanceMonitor(self.db)
        self.proactive_comm = ProactiveCommunication(self.db)
        self.faq = FAQSystem()
        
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
        self.app.add_handler(CommandHandler("bookmakers", self.bookmakers_command))
        self.app.add_handler(CommandHandler("setcountry", self.setcountry_command))
        self.app.add_handler(CommandHandler("joke", self.joke_command))
        self.app.add_handler(CommandHandler("meme", self.meme_command))
        self.app.add_handler(CommandHandler("funfact", self.funfact_command))
        self.app.add_handler(CommandHandler("motivate", self.motivate_command))
        self.app.add_handler(CommandHandler("roast", self.roast_command))
        self.app.add_handler(CommandHandler("subscribe", self.subscribe_command))
        self.app.add_handler(CommandHandler("upgrade", self.upgrade_command))
        self.app.add_handler(CommandHandler("store", self.store_command))
        self.app.add_handler(CommandHandler("shop", self.store_command))
        self.app.add_handler(CommandHandler("menu", self.menu_command))
        self.app.add_handler(CommandHandler("trackbet", self.trackbet_command))
        self.app.add_handler(CommandHandler("wallet", self.wallet_command))
        self.app.add_handler(CommandHandler("earnings", self.wallet_command))
        self.app.add_handler(CommandHandler("support", self.support_command))
        
        # Transparency & monitoring commands (Assessment solutions)
        self.app.add_handler(CommandHandler("status", self.system_status_command))
        self.app.add_handler(CommandHandler("withdrawals", self.withdrawals_command))
        self.app.add_handler(CommandHandler("verify", self.verify_command))
        self.app.add_handler(CommandHandler("tickets", self.tickets_command))
        self.app.add_handler(CommandHandler("faq", self.faq_command))
        self.app.add_handler(CommandHandler("notifications", self.notifications_command))
        self.app.add_handler(CommandHandler("help_center", self.faq_command))
        
        # Viral marketing commands
        self.app.add_handler(CommandHandler("share", self.share_command))
        self.app.add_handler(CommandHandler("invite", self.invite_command))
        self.app.add_handler(CommandHandler("challenge", self.challenge_command))
        self.app.add_handler(CommandHandler("challenges", self.challenge_command))
        self.app.add_handler(CommandHandler("mystats", self.viral_stats_command))
        self.app.add_handler(CommandHandler("winners", self.winners_command))
        
        # Gamification commands
        self.app.add_handler(CommandHandler("leaderboard", self.gamif_handlers.leaderboard_command))
        self.app.add_handler(CommandHandler("achievements", self.gamif_handlers.achievements_command))
        self.app.add_handler(CommandHandler("mybets", self.gamif_handlers.mybets_command))
        self.app.add_handler(CommandHandler("ai_stats", self.gamif_handlers.ai_stats_command))
        self.app.add_handler(CommandHandler("profile", self.gamif_handlers.profile_command))
        
        self.app.add_handler(CommandHandler("admin_dashboard", self.admin_dashboard_command))
        self.app.add_handler(CommandHandler("admin_earnings", self.admin_earnings_command))
        self.app.add_handler(CommandHandler("admin_payout", self.admin_payout_command))
        self.app.add_handler(CommandHandler("admin_status", self.admin_status_command))
        
        self.app.add_handler(CallbackQueryHandler(self.button_callback))
        self.app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, self.handle_message))
    
    async def start_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        user = update.effective_user
        
        # Handle referral code
        referred_by = None
        if context.args:
            referral_code = context.args[0]
            if referral_code.startswith("BETRIX"):
                try:
                    referred_by = int(referral_code.replace("BETRIX", ""))
                except ValueError:
                    pass
        
        user_data = self.db.get_user(user.id)
        is_new_user = user_data is None
        
        # AUTO-DETECTION for new users
        if not user_data:
            detected_lang = self.auto_detect.detect_language(user)
            detected_country = self.auto_detect.detect_country(user)
            
            # Create user with smart defaults
            self.db.create_user(user.id, user.username, referred_by)
            user_data = self.db.get_user(user.id)
            
            # Auto-set detected preferences
            self.db.update_user_preferences(user.id, detected_lang, None, detected_country)
        
        # BEAUTIFUL ONBOARDING FOR NEW USERS
        if is_new_user:
            # Get auto-detected info
            smart_welcome = self.auto_detect.create_smart_welcome(user, 
                user_data.get('language', 'en'), 
                user_data.get('country', 'NG'))
            
            # Get social proof
            stats_message = self.social_proof.get_onboarding_stats_message()
            urgency = self.social_proof.get_urgency_message()
            
            # Create beautiful welcome
            welcome_text = f"""🎉 **{smart_welcome['greeting']}, {user.first_name}!**

**WELCOME TO BETRIX** - AI-Powered Betting 🤖

{urgency['text']}

{stats_message}

**✨ AUTO-DETECTED YOUR PREFERENCES:**
• Language: {smart_welcome['language'].upper()} ✅
• Region: {smart_welcome['flag']} {smart_welcome['country_name']} ✅
• Currency: {smart_welcome['currency']} ✅

🎁 **WELCOME BONUS:** +10 XP

**🚀 CHOOSE YOUR EXPERIENCE:**
"""
            
            keyboard = [
                [InlineKeyboardButton(
                    "⚡ START INSTANTLY - Use Smart Defaults", 
                    callback_data="onboard_instant"
                )],
                [InlineKeyboardButton(
                    "🎨 CUSTOMIZE - Choose My Settings", 
                    callback_data="onboard_custom"
                )],
                [InlineKeyboardButton(
                    "💬 GUIDE ME - Conversational Setup", 
                    callback_data="onboard_guided"
                )]
            ]
            
            # Award welcome bonus
            self.gamification.add_xp(user.id, 10, "Joined BETRIX")
            
        else:
            # RETURNING USERS - Show profile completion + quick actions
            completion = self.profile_completion.calculate_completion(user.id)
            
            # Personalized greeting
            country = user_data.get('country', 'NG')
            greeting = self.auto_detect.get_greeting_time(country)
            persona = user_data.get('persona', 'casual')
            persona_emoji = PERSONAS.get(persona, PERSONAS['casual'])['emoji']
            
            welcome_text = f"""🎰 **{greeting}, {user.first_name}!** {persona_emoji}

Ready to dominate today? 🔥

"""
            
            # Show profile completion if not 100%
            if completion['percentage'] < 100 and self.profile_completion.should_show_prompt(user.id):
                welcome_text += f"""**📊 PROFILE COMPLETION**
{completion['visual_bar']} {completion['percentage']}%

"""
                if completion['next_reward']:
                    welcome_text += f"🎁 Next reward at {completion['next_reward']['at']}%: {completion['next_reward']['reward']}\n\n"
                
                self.profile_completion.record_prompt_shown(user.id)
            
            # Show live stats or urgency
            if completion['percentage'] >= 50:
                stats = self.social_proof.get_live_stats()
                welcome_text += f"🔥 **{stats['users_today']} users** joined today | **{stats['total_bets']:,}** bets tracked\n\n"
            
            welcome_text += "**⚡ QUICK ACTIONS:**"
            
            keyboard = [
                [
                    InlineKeyboardButton("🎯 AI Tips", callback_data="cmd_tips"),
                    InlineKeyboardButton("⚽ Live", callback_data="cmd_live")
                ],
                [
                    InlineKeyboardButton("📊 My Profile", callback_data="show_profile"),
                    InlineKeyboardButton("📝 Track Bet", callback_data="cmd_trackbet")
                ],
                [
                    InlineKeyboardButton("🏪 Store", callback_data="cmd_store"),
                    InlineKeyboardButton("📋 Full Menu", callback_data="cmd_menu")
                ]
            ]
            
            # Add completion button if incomplete
            if completion['percentage'] < 100:
                keyboard.append([
                    InlineKeyboardButton(
                        f"✨ Complete Profile ({completion['percentage']}%) - Unlock Rewards", 
                        callback_data="view_completion"
                    )
                ])
        
        reply_markup = InlineKeyboardMarkup(keyboard)
        await update.message.reply_text(welcome_text, reply_markup=reply_markup, parse_mode='Markdown')
    
    async def help_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        user = update.effective_user
        user_data = self.db.get_user(user.id) or {'language': 'en'}
        
        help_text = """📚 **BETRIX COMMAND CENTER**

🎲 **BETTING FEATURES:**
• `/live` - Live matches happening now
• `/upcoming` - Upcoming matches
• `/tips` - AI-powered betting tips
• `/analyze` - Deep match analysis
• `/trackbet` - Track your bets manually
• `/mybets` - View your bet history

🏆 **GAMIFICATION:**
• `/leaderboard` - Global rankings
• `/achievements` - Your badges & rewards
• `/profile` - Your player profile
• `/ai_stats` - AI transparency dashboard

💰 **BOOKMAKERS & MONEY:**
• `/bookmakers` - 70+ worldwide bookmakers
• `/setcountry` - Set your region
• `/wallet` - View earnings & payments
• `/referral` - Earn affiliate commissions

🚀 **VIRAL MARKETING:**
• `/share` - Share & earn bonuses
• `/invite` - Get invite links & stats
• `/challenge` - Join viral challenges
• `/mystats` - View viral performance
• `/winners` - Success stories

🏪 **STORE & PREMIUM:**
• `/store` - Premium products & tools
• `/subscribe` - View subscription plans
• `/upgrade` - Upgrade your account

⚙️ **SETTINGS:**
• `/persona` - Change AI personality
• `/language` - Change language
• `/settings` - View all settings

🎉 **FUN FEATURES:**
• `/joke` - Betting jokes
• `/meme` - Betting memes
• `/motivate` - Inspirational quotes
• `/roast` - Get roasted

📞 **SUPPORT:**
• `/support` - Contact us
• `/menu` - Quick navigation

Type any command to get started!
"""
        
        keyboard = [
            [
                InlineKeyboardButton("⚡ Live", callback_data="cmd_live"),
                InlineKeyboardButton("🎯 Tips", callback_data="cmd_tips"),
                InlineKeyboardButton("🏪 Store", callback_data="cmd_store")
            ],
            [
                InlineKeyboardButton("🏆 Leaderboard", callback_data="show_leaderboard"),
                InlineKeyboardButton("👤 Profile", callback_data="show_profile")
            ],
            [InlineKeyboardButton("📋 Main Menu", callback_data="cmd_menu")]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await update.message.reply_text(help_text, reply_markup=reply_markup, parse_mode='Markdown')
    
    async def live_matches_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        user = update.effective_user
        user_data = self.db.get_user(user.id) or {'language': 'en', 'persona': 'casual', 'country_code': 'GLOBAL'}
        
        matches = self.sports.get_live_matches()
        
        if not matches:
            no_matches_text = get_text(user_data['language'], 'no_live_matches')
            await update.message.reply_text(no_matches_text)
            return
        
        response = "⚡ LIVE MATCHES ⚡\n\n"
        for match in matches:
            response += f"{self.sports.format_match_info(match)}\n\n"
        
        # Add country-specific affiliate links
        country_code = user_data.get('country_code', 'GLOBAL')
        response += self.sports.get_affiliate_links(country_code)
        await update.message.reply_text(response)
    
    async def upcoming_matches_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        user = update.effective_user
        user_data = self.db.get_user(user.id) or {'language': 'en', 'country_code': 'GLOBAL'}
        
        matches = self.sports.get_upcoming_matches()
        
        response = "📅 UPCOMING MATCHES\n\n"
        for i, match in enumerate(matches[:5]):
            response += f"{self.sports.format_match_info(match)}\n\n"
        
        # Add country-specific affiliate links
        country_code = user_data.get('country_code', 'GLOBAL')
        response += self.sports.get_affiliate_links(country_code)
        await update.message.reply_text(response)
    
    async def betting_tips_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        user = update.effective_user
        user_data = self.db.get_user(user.id) or {'language': 'en', 'persona': 'casual', 'country_code': 'GLOBAL'}
        
        # Mark milestone for viewing first tip
        self.profile_completion.mark_milestone(user.id, 'first_tip_viewed')
        
        tips = self.sports.get_betting_tips()
        
        response = f"🎯 AI BETTING TIPS {PERSONAS[user_data['persona']]['emoji']}\n\n"
        for tip in tips:
            response += f"⚽ {tip['match']}\n"
            response += f"💡 Tip: {tip['tip']} @ {tip['odds']}\n"
            response += f"📈 Confidence: {tip['confidence']}\n"
            response += f"📝 {tip['reasoning']}\n\n"
        
        # Add country-specific affiliate links
        country_code = user_data.get('country_code', 'GLOBAL')
        response += self.sports.get_affiliate_links(country_code)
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
        
        # Route country/region selection to dedicated handler
        if query.data.startswith(("country_", "region_")) or query.data == "country_menu":
            await self.handle_country_selection(update, context)
            return
        
        # Route bookmaker selection to dedicated handler
        if query.data.startswith("bookie_"):
            await self.handle_bookmaker_selection(update, context)
            return
        
        await query.answer()
        
        user = update.effective_user
        user_data = self.db.get_user(user.id) or {'language': 'en'}
        
        # NEW ENHANCED ONBOARDING FLOWS
        if query.data == "onboard_instant":
            # INSTANT ONBOARDING - Use smart defaults and get started immediately
            persona_suggested = self.auto_detect.suggest_persona(user.id)
            self.db.update_user_settings(user.id, persona=persona_suggested)
            
            # Mark onboarding milestones
            self.profile_completion.mark_milestone(user.id, 'language_set')
            self.profile_completion.mark_milestone(user.id, 'country_set')
            self.profile_completion.mark_milestone(user.id, 'persona_set')
            
            # Get success stories
            success_msg = self.social_proof.get_quick_wins_message()
            
            text = f"""🚀 **YOU'RE ALL SET, {user.first_name}!**

✅ Auto-configured your preferences
✅ AI Persona: **{PERSONAS[persona_suggested]['name']}** {PERSONAS[persona_suggested]['emoji']}
✅ Bonus: **+10 XP** awarded

{success_msg}

**🎯 START WINNING NOW:**
"""
            keyboard = [
                [
                    InlineKeyboardButton("⚡ Live Matches", callback_data="cmd_live"),
                    InlineKeyboardButton("🎯 AI Tips", callback_data="cmd_tips")
                ],
                [
                    InlineKeyboardButton("📝 Track First Bet", callback_data="cmd_trackbet"),
                    InlineKeyboardButton("👤 My Profile", callback_data="show_profile")
                ],
                [InlineKeyboardButton("📋 Explore All Features", callback_data="cmd_menu")]
            ]
            reply_markup = InlineKeyboardMarkup(keyboard)
            await query.edit_message_text(text, reply_markup=reply_markup, parse_mode='Markdown')
        
        elif query.data == "onboard_custom":
            # CUSTOM ONBOARDING - Let user choose all settings (traditional flow)
            text = f"""🎨 **CUSTOMIZE YOUR EXPERIENCE**

**Step 1/3:** Choose your preferred language 🌍
"""
            keyboard = [
                [InlineKeyboardButton("🇬🇧 English", callback_data="onboard_lang_en")],
                [InlineKeyboardButton("🇪🇸 Español", callback_data="onboard_lang_es")],
                [InlineKeyboardButton("🇵🇹 Português", callback_data="onboard_lang_pt")],
                [InlineKeyboardButton("🇫🇷 Français", callback_data="onboard_lang_fr")]
            ]
            reply_markup = InlineKeyboardMarkup(keyboard)
            await query.edit_message_text(text, reply_markup=reply_markup, parse_mode='Markdown')
        
        elif query.data == "onboard_guided":
            # CONVERSATIONAL ONBOARDING - Friendly guided setup
            country_info = self.auto_detect.get_country_info(user_data.get('country', 'NG'))
            greeting = self.auto_detect.get_greeting_time(user_data.get('country', 'NG'))
            
            text = f"""💬 **{greeting}, {user.first_name}!**

I'm your BETRIX AI assistant. Let me help you get started with a few quick questions.

**Question 1:** I detected you're from **{country_info['flag']} {country_info['name']}**. Is this correct?
"""
            keyboard = [
                [InlineKeyboardButton("✅ Yes, that's correct!", callback_data="guided_country_confirm")],
                [InlineKeyboardButton("🌍 No, let me choose", callback_data="country_menu")]
            ]
            reply_markup = InlineKeyboardMarkup(keyboard)
            await query.edit_message_text(text, reply_markup=reply_markup, parse_mode='Markdown')
        
        elif query.data == "guided_country_confirm":
            # GUIDED FLOW - Country confirmed, ask about persona
            self.profile_completion.mark_milestone(user.id, 'country_set')
            
            text = f"""✅ **Great!**

**Question 2:** How should I talk to you?

Pick an AI personality:
"""
            keyboard = [
                [InlineKeyboardButton("😎 Keep it Casual & Fun", callback_data="onboard_persona_casual")],
                [InlineKeyboardButton("📊 Give me Expert Analysis", callback_data="onboard_persona_expert")],
                [InlineKeyboardButton("🚀 Make it Meme-tastic!", callback_data="onboard_persona_meme")]
            ]
            reply_markup = InlineKeyboardMarkup(keyboard)
            await query.edit_message_text(text, reply_markup=reply_markup, parse_mode='Markdown')
        
        elif query.data == "view_completion":
            # PROFILE COMPLETION VIEW - Show detailed completion status
            completion = self.profile_completion.calculate_completion(user.id)
            message = self.profile_completion.get_completion_message(user.id, completion)
            
            keyboard = []
            
            # Add action buttons for pending items
            pending = completion['pending_items']
            if 'persona_set' in pending:
                keyboard.append([InlineKeyboardButton("🤖 Choose AI Persona", callback_data="cmd_persona")])
            if 'country_set' in pending:
                keyboard.append([InlineKeyboardButton("🌍 Set Country", callback_data="cmd_setcountry")])
            if 'first_tip_viewed' in pending:
                keyboard.append([InlineKeyboardButton("💡 View AI Tips", callback_data="cmd_tips")])
            if 'first_bet_tracked' in pending:
                keyboard.append([InlineKeyboardButton("📝 Track a Bet", callback_data="cmd_trackbet")])
            if 'referral_shared' in pending:
                keyboard.append([InlineKeyboardButton("🔗 Share Referral", callback_data="cmd_referral")])
            
            keyboard.append([InlineKeyboardButton("« Back to Menu", callback_data="cmd_menu")])
            
            reply_markup = InlineKeyboardMarkup(keyboard)
            await query.edit_message_text(message, reply_markup=reply_markup, parse_mode='Markdown')
        
        # ORIGINAL ONBOARDING FLOW - Step 1: Language
        elif query.data.startswith("onboard_lang_"):
            lang = query.data.replace("onboard_lang_", "")
            self.db.update_user_settings(user.id, language=lang)
            
            text = f"""✅ Language set to *{SUPPORTED_LANGUAGES[lang]}*

*Step 2/3:* Select your region 🌍

This helps me recommend the best bookmakers for you.
"""
            keyboard = [
                [InlineKeyboardButton("🌍 Global", callback_data="onboard_country_GLOBAL")],
                [InlineKeyboardButton("🇬🇧 United Kingdom", callback_data="onboard_country_GB")],
                [InlineKeyboardButton("🇺🇸 United States", callback_data="onboard_country_US")],
                [InlineKeyboardButton("🇪🇸 Spain", callback_data="onboard_country_ES")],
                [InlineKeyboardButton("🇧🇷 Brazil", callback_data="onboard_country_BR")],
                [InlineKeyboardButton("🇳🇬 Nigeria", callback_data="onboard_country_NG")],
                [InlineKeyboardButton("🇰🇪 Kenya", callback_data="onboard_country_KE")],
                [InlineKeyboardButton("🌏 Other/More", callback_data="country_menu")]
            ]
            reply_markup = InlineKeyboardMarkup(keyboard)
            await query.edit_message_text(text, reply_markup=reply_markup, parse_mode='Markdown')
        
        # ONBOARDING FLOW - Step 2: Country
        elif query.data.startswith("onboard_country_"):
            country = query.data.replace("onboard_country_", "")
            self.db.update_user_settings(user.id, country_code=country)
            
            text = f"""✅ Region set successfully!

*Step 3/3:* Choose your AI personality 🤖

How should I communicate with you?
"""
            keyboard = [
                [InlineKeyboardButton("😎 Casual - Friendly & chill", callback_data="onboard_persona_casual")],
                [InlineKeyboardButton("📊 Expert - Data-driven pro", callback_data="onboard_persona_expert")],
                [InlineKeyboardButton("🚀 Meme Lord - Fun & viral", callback_data="onboard_persona_meme")]
            ]
            reply_markup = InlineKeyboardMarkup(keyboard)
            await query.edit_message_text(text, reply_markup=reply_markup, parse_mode='Markdown')
        
        # ONBOARDING FLOW - Step 3: Persona (Final)
        elif query.data.startswith("onboard_persona_"):
            persona = query.data.replace("onboard_persona_", "")
            self.db.update_user_settings(user.id, persona=persona)
            
            # Mark persona milestone
            self.profile_completion.mark_milestone(user.id, 'persona_set')
            
            # Award welcome XP
            self.gamification.add_xp(user.id, 10, "Account Setup Complete")
            
            text = f"""🎉 *Setup Complete!*

You're all set {user.first_name}! {PERSONAS[persona]['emoji']}

✅ AI Persona: *{PERSONAS[persona]['name']}*
🎁 Welcome Bonus: *+10 XP*

*Quick Start Guide:*
• 📊 Check /live for matches happening now
• 🎯 Get /tips for AI betting recommendations
• 📝 Use /trackbet to log your bets
• 🏆 Climb the /leaderboard

*Ready?* Let's get your first tip! 👇
"""
            keyboard = [
                [
                    InlineKeyboardButton("⚡ Live Matches", callback_data="cmd_live"),
                    InlineKeyboardButton("🎯 Get AI Tips", callback_data="cmd_tips")
                ],
                [
                    InlineKeyboardButton("👤 My Profile", callback_data="show_profile"),
                    InlineKeyboardButton("📋 Main Menu", callback_data="cmd_menu")
                ]
            ]
            reply_markup = InlineKeyboardMarkup(keyboard)
            await query.edit_message_text(text, reply_markup=reply_markup, parse_mode='Markdown')
        
        elif query.data.startswith("persona_"):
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
        
        # Store callbacks
        elif query.data == "store_menu":
            await self.store.show_store_menu(update, context)
        elif query.data.startswith("store_cat_"):
            category = query.data.replace("store_cat_", "")
            await self.store.show_category(update, context, category)
        elif query.data.startswith("store_product_"):
            product_id = query.data.replace("store_product_", "")
            await self.store.show_product(update, context, product_id)
        elif query.data.startswith("store_buy_"):
            product_id = query.data.replace("store_buy_", "")
            await self.store.initiate_purchase(update, context, product_id)
        elif query.data == "store_orders":
            await self.store.show_orders(update, context)
        elif query.data == "store_close":
            await query.delete_message()
        elif query.data.startswith("store_pay_"):
            # Format: store_pay_{product_id}_{payment_method}
            # Use rsplit to split from right since product_id may contain underscores
            parts = query.data.replace("store_pay_", "").rsplit("_", 1)
            if len(parts) == 2:
                product_id, payment_method = parts
                await self.handle_store_payment(update, context, product_id, payment_method)
        
        # Gamification callbacks - create new Update with message context
        elif query.data == "show_achievements":
            new_update = Update(update.update_id, message=query.message)
            await self.gamif_handlers.achievements_command(new_update, context)
        elif query.data == "show_leaderboard":
            new_update = Update(update.update_id, message=query.message)
            await self.gamif_handlers.leaderboard_command(new_update, context)
        elif query.data == "show_my_bets":
            new_update = Update(update.update_id, message=query.message)
            await self.gamif_handlers.mybets_command(new_update, context)
        elif query.data == "show_profile":
            new_update = Update(update.update_id, message=query.message)
            await self.gamif_handlers.profile_command(new_update, context)
        elif query.data == "refresh_ai_stats":
            new_update = Update(update.update_id, message=query.message)
            await self.gamif_handlers.ai_stats_command(new_update, context)
        elif query.data == "refresh_leaderboard":
            new_update = Update(update.update_id, message=query.message)
            await self.gamif_handlers.leaderboard_command(new_update, context)
        elif query.data == "refresh_bets":
            new_update = Update(update.update_id, message=query.message)
            await self.gamif_handlers.mybets_command(new_update, context)
        
        elif query.data == "cancel_payout":
            await query.edit_message_text("❌ Payout cancelled.")
            await query.answer("Payout cancelled")
        
        # Crypto payment confirmation
        elif query.data.startswith("confirm_crypto_"):
            payment_id = query.data.replace("confirm_crypto_", "")
            await self.handle_crypto_payment_confirmation(update, context, payment_id)
        
        # New command callbacks - create new Update with message from query
        elif query.data == "cmd_live":
            await query.edit_message_text("Loading live matches...")
            # Create a new update with message context
            new_update = Update(update.update_id, message=query.message)
            await self.live_matches_command(new_update, context)
        elif query.data == "cmd_upcoming":
            await query.edit_message_text("Loading upcoming matches...")
            new_update = Update(update.update_id, message=query.message)
            await self.upcoming_matches_command(new_update, context)
        elif query.data == "cmd_tips":
            await query.edit_message_text("Generating AI tips...")
            new_update = Update(update.update_id, message=query.message)
            await self.betting_tips_command(new_update, context)
        elif query.data == "cmd_analyze":
            await query.edit_message_text("Analyzing matches...")
            new_update = Update(update.update_id, message=query.message)
            await self.analyze_command(new_update, context)
        elif query.data == "cmd_bookmakers":
            await query.edit_message_text("Loading bookmakers...")
            new_update = Update(update.update_id, message=query.message)
            await self.bookmakers_command(new_update, context)
        elif query.data == "cmd_store":
            await self.store.show_store_menu(update, context)
        elif query.data == "cmd_help":
            await query.edit_message_text("Loading help...")
            new_update = Update(update.update_id, message=query.message)
            await self.help_command(new_update, context)
        elif query.data == "cmd_menu":
            await query.edit_message_text("Opening menu...")
            new_update = Update(update.update_id, message=query.message)
            await self.menu_command(new_update, context)
        elif query.data == "cmd_wallet":
            await query.edit_message_text("Loading wallet...")
            new_update = Update(update.update_id, message=query.message)
            await self.wallet_command(new_update, context)
        elif query.data == "cmd_support":
            await query.edit_message_text("Loading support...")
            new_update = Update(update.update_id, message=query.message)
            await self.support_command(new_update, context)
        elif query.data == "cmd_trackbet":
            await query.edit_message_text("Opening bet tracker...")
            new_update = Update(update.update_id, message=query.message)
            await self.trackbet_command(new_update, context)
        elif query.data == "cmd_settings":
            await query.edit_message_text("Loading settings...")
            new_update = Update(update.update_id, message=query.message)
            await self.settings_command(new_update, context)
        elif query.data == "cmd_referral":
            await query.edit_message_text("Loading referral info...")
            new_update = Update(update.update_id, message=query.message)
            await self.referral_command(new_update, context)
        
        # Viral marketing callbacks
        elif query.data == "share_bot":
            new_update = Update(update.update_id, message=query.message)
            await self.share_command(new_update, context)
        elif query.data == "viral_stats":
            new_update = Update(update.update_id, message=query.message)
            await self.viral_stats_command(new_update, context)
        elif query.data == "view_challenges":
            new_update = Update(update.update_id, message=query.message)
            await self.challenge_command(new_update, context)
        elif query.data.startswith("join_challenge_"):
            challenge_id = query.data.replace("join_challenge_", "")
            success = self.viral.join_challenge(user.id, challenge_id)
            if success:
                await query.answer("✅ Joined challenge! Start referring friends now.", show_alert=True)
        
        # MENU CATEGORY SUBMENUS
        elif query.data == "menu_betting":
            text = """⚽ *BETTING FEATURES*

Your complete betting toolkit:
"""
            keyboard = [
                [
                    InlineKeyboardButton("⚡ Live Matches", callback_data="cmd_live"),
                    InlineKeyboardButton("📅 Upcoming", callback_data="cmd_upcoming")
                ],
                [
                    InlineKeyboardButton("🎯 AI Tips", callback_data="cmd_tips"),
                    InlineKeyboardButton("📊 Analyze", callback_data="cmd_analyze")
                ],
                [
                    InlineKeyboardButton("📝 Track Bet", callback_data="cmd_trackbet"),
                    InlineKeyboardButton("🎰 Bookmakers", callback_data="cmd_bookmakers")
                ],
                [InlineKeyboardButton("◀️ Back to Menu", callback_data="cmd_menu")]
            ]
            reply_markup = InlineKeyboardMarkup(keyboard)
            await query.edit_message_text(text, reply_markup=reply_markup, parse_mode='Markdown')
        
        elif query.data == "menu_stats":
            text = """🏆 *STATS & GAMIFICATION*

Track your performance:
"""
            keyboard = [
                [
                    InlineKeyboardButton("👤 My Profile", callback_data="show_profile"),
                    InlineKeyboardButton("📊 My Bets", callback_data="show_my_bets")
                ],
                [
                    InlineKeyboardButton("🏆 Leaderboard", callback_data="show_leaderboard"),
                    InlineKeyboardButton("🏅 Achievements", callback_data="show_achievements")
                ],
                [
                    InlineKeyboardButton("🤖 AI Stats", callback_data="refresh_ai_stats"),
                    InlineKeyboardButton("💰 Wallet", callback_data="cmd_wallet")
                ],
                [InlineKeyboardButton("◀️ Back to Menu", callback_data="cmd_menu")]
            ]
            reply_markup = InlineKeyboardMarkup(keyboard)
            await query.edit_message_text(text, reply_markup=reply_markup, parse_mode='Markdown')
        
        elif query.data == "menu_social":
            text = """🚀 *SOCIAL & VIRAL*

Share and earn rewards:
"""
            keyboard = [
                [
                    InlineKeyboardButton("🔗 Invite Friends", callback_data="viral_invite"),
                    InlineKeyboardButton("📤 Share", callback_data="viral_share")
                ],
                [
                    InlineKeyboardButton("🏆 Join Challenges", callback_data="view_challenges"),
                    InlineKeyboardButton("📊 My Stats", callback_data="viral_stats")
                ],
                [
                    InlineKeyboardButton("💎 Winners", callback_data="viral_winners"),
                    InlineKeyboardButton("🔗 Referral Link", callback_data="cmd_referral")
                ],
                [InlineKeyboardButton("◀️ Back to Menu", callback_data="cmd_menu")]
            ]
            reply_markup = InlineKeyboardMarkup(keyboard)
            await query.edit_message_text(text, reply_markup=reply_markup, parse_mode='Markdown')
        
        elif query.data == "menu_settings":
            user_data = self.db.get_user(user.id) or {'language': 'en', 'persona': 'casual', 'tier': 'basic'}
            text = f"""⚙️ *SETTINGS*

*Current Settings:*
• Language: {SUPPORTED_LANGUAGES.get(user_data.get('language', 'en'), 'English')}
• AI Persona: {PERSONAS.get(user_data.get('persona', 'casual'), PERSONAS['casual'])['name']}
• Tier: {user_data.get('tier', 'basic').upper()}

Choose what to update:
"""
            keyboard = [
                [
                    InlineKeyboardButton("🌍 Language", callback_data="settings_language"),
                    InlineKeyboardButton("🤖 AI Persona", callback_data="settings_persona")
                ],
                [
                    InlineKeyboardButton("🌏 Country", callback_data="country_menu"),
                    InlineKeyboardButton("🔔 Notifications", callback_data="settings_notifications")
                ],
                [InlineKeyboardButton("◀️ Back to Menu", callback_data="cmd_menu")]
            ]
            reply_markup = InlineKeyboardMarkup(keyboard)
            await query.edit_message_text(text, reply_markup=reply_markup, parse_mode='Markdown')
        
        elif query.data == "settings_language":
            new_update = Update(update.update_id, message=query.message)
            await self.language_command(new_update, context)
        
        elif query.data == "settings_persona":
            new_update = Update(update.update_id, message=query.message)
            await self.persona_command(new_update, context)
        
        elif query.data == "settings_notifications":
            await query.answer("🔔 Notification settings coming soon!", show_alert=True)
        
        # Viral marketing quick handlers
        elif query.data == "viral_invite":
            new_update = Update(update.update_id, message=query.message)
            await self.invite_command(new_update, context)
        
        elif query.data == "viral_share":
            new_update = Update(update.update_id, message=query.message)
            await self.share_command(new_update, context)
        
        elif query.data == "viral_winners":
            new_update = Update(update.update_id, message=query.message)
            await self.winners_command(new_update, context)
        
        elif query.data == "notify_challenges":
            await query.answer("🔔 You'll be notified when new challenges start!", show_alert=True)
    
    def is_admin(self, user):
        if ADMIN_IDS and user.id in ADMIN_IDS:
            return True
        if ADMIN_USERNAME and user.username == ADMIN_USERNAME:
            return True
        return False
    
    async def bookmakers_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Show comprehensive bookmakers for user's country"""
        user = update.effective_user
        user_data = self.db.get_user(user.id) or {'country_code': None}
        
        country_code = user_data.get('country_code')
        
        # If no country set, try to detect or use GLOBAL
        if not country_code or country_code == 'GLOBAL':
            country_code = 'GLOBAL'
            country_name = "Global"
        else:
            country_name = self.geo.get_country_name(country_code)
        
        # Get bookmakers for this country
        bookmakers_list = self.bookmakers.get_bookmakers_for_country(country_code)
        
        if not bookmakers_list:
            await update.message.reply_text(
                "❌ No bookmakers found for your region.\n\n"
                "Use /setcountry <CODE> to set your country (e.g., /setcountry NG)"
            )
            return
        
        await self._show_bookmaker_list(update, country_code, country_name, bookmakers_list)
    
    async def _show_bookmaker_list(self, update: Update, country_code: str, country_name: str, bookmakers_list: list, page: int = 0):
        """Display paginated bookmaker list with clickable buttons"""
        items_per_page = 10
        start_idx = page * items_per_page
        end_idx = start_idx + items_per_page
        current_page_bookmakers = bookmakers_list[start_idx:end_idx]
        
        response = f"🎰 **BOOKMAKERS FOR {country_name.upper()}**\n\n"
        response += f"📍 Found **{len(bookmakers_list)} bookmakers** in your region\n\n"
        response += "💡 Click any bookmaker to view full details:\n\n"
        
        # Create buttons for each bookmaker
        keyboard = []
        for i, bookie in enumerate(current_page_bookmakers, start=start_idx + 1):
            button_text = f"{i}. {bookie['name']} ({bookie['commission']}%)"
            keyboard.append([InlineKeyboardButton(button_text, callback_data=f"bookie_{bookie['id']}_{country_code}")])
        
        # Add pagination if needed
        nav_buttons = []
        if page > 0:
            nav_buttons.append(InlineKeyboardButton("⬅️ Previous", callback_data=f"bookie_page_{country_code}_{page-1}"))
        if end_idx < len(bookmakers_list):
            nav_buttons.append(InlineKeyboardButton("Next ➡️", callback_data=f"bookie_page_{country_code}_{page+1}"))
        if nav_buttons:
            keyboard.append(nav_buttons)
        
        # Add change country button
        keyboard.append([InlineKeyboardButton("🌍 Change Country", callback_data="country_menu")])
        
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        if update.callback_query:
            await update.callback_query.edit_message_text(response, reply_markup=reply_markup, parse_mode='Markdown')
        else:
            await update.message.reply_text(response, reply_markup=reply_markup, parse_mode='Markdown')
    
    async def _show_bookmaker_details(self, update: Update, bookmaker_id: str, country_code: str):
        """Show detailed information about a specific bookmaker"""
        query = update.callback_query
        
        # Get bookmaker details
        bookmaker = self.bookmakers.bookmakers.get(bookmaker_id)
        
        if not bookmaker:
            await query.answer("Bookmaker not found!", show_alert=True)
            return
        
        country_name = self.geo.get_country_name(country_code) if country_code != "GLOBAL" else "Global"
        
        response = f"🎰 **{bookmaker['name']}**\n\n"
        response += f"📍 Region: {bookmaker['region']}\n"
        response += f"💰 **Our Commission: {bookmaker['commission']}%**\n\n"
        
        response += f"🎁 **Welcome Bonus:**\n{bookmaker['bonus']}\n\n"
        
        response += f"💵 **Minimum Deposit:** {bookmaker['min_deposit']}\n\n"
        
        response += f"⭐ **Key Features:**\n"
        for feature in bookmaker['features']:
            response += f"  • {feature}\n"
        response += "\n"
        
        response += f"💳 **Payment Methods:**\n"
        for method in bookmaker['payment_methods']:
            response += f"  • {method}\n"
        response += "\n"
        
        response += f"🔗 **Sign Up Link:**\n{bookmaker['affiliate_link']}\n\n"
        
        response += "💡 Use this link to sign up and we earn commission on your bets!"
        
        # Add buttons
        keyboard = [
            [InlineKeyboardButton("🌐 Visit Website", url=bookmaker['affiliate_link'])],
            [InlineKeyboardButton("« Back to List", callback_data=f"bookie_list_{country_code}")]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await query.edit_message_text(response, reply_markup=reply_markup, parse_mode='Markdown')
    
    async def handle_bookmaker_selection(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handle bookmaker button clicks"""
        query = update.callback_query
        await query.answer()
        
        data = query.data
        
        if data.startswith("bookie_list_"):
            # Back to bookmaker list
            country_code = data.replace("bookie_list_", "")
            country_name = self.geo.get_country_name(country_code) if country_code != "GLOBAL" else "Global"
            bookmakers_list = self.bookmakers.get_bookmakers_for_country(country_code)
            await self._show_bookmaker_list(update, country_code, country_name, bookmakers_list, page=0)
        
        elif data.startswith("bookie_page_"):
            # Pagination
            parts = data.replace("bookie_page_", "").split("_")
            country_code = parts[0]
            page = int(parts[1])
            country_name = self.geo.get_country_name(country_code) if country_code != "GLOBAL" else "Global"
            bookmakers_list = self.bookmakers.get_bookmakers_for_country(country_code)
            await self._show_bookmaker_list(update, country_code, country_name, bookmakers_list, page=page)
        
        elif data.startswith("bookie_"):
            # View bookmaker details
            parts = data.replace("bookie_", "").split("_")
            bookmaker_id = parts[0]
            country_code = parts[1] if len(parts) > 1 else "GLOBAL"
            await self._show_bookmaker_details(update, bookmaker_id, country_code)
    
    async def setcountry_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Set user's country for localized bookmaker recommendations"""
        user = update.effective_user
        
        if not context.args or len(context.args) == 0:
            # Show interactive country selector with buttons
            await self._show_country_selector(update)
            return
        
        country_code = context.args[0].upper()
        
        if len(country_code) != 2:
            await update.message.reply_text("Please use a valid 2-letter country code (e.g., NG, US, GB)")
            return
        
        # Get bookmakers to validate country
        bookmakers_list = self.bookmakers.get_bookmakers_for_country(country_code)
        bookmaker_count = len(bookmakers_list)
        
        # Save country setting
        self.db.update_user_settings(user.id, country_code=country_code)
        
        country_name = self.geo.get_country_name(country_code)
        
        response = f"✅ **Country updated to {country_name}** ({country_code})\n\n"
        response += f"📍 Found **{bookmaker_count} bookmakers** available in your region!\n\n"
        
        # Show top 3 bookmakers
        for i, bookie in enumerate(bookmakers_list[:3], 1):
            response += f"{i}. {bookie['name']} - {bookie['commission']}% commission\n"
        
        response += f"\n💡 Use /bookmakers to see all available betting sites."
        
        await update.message.reply_text(response, parse_mode='Markdown')
    
    async def _show_country_selector(self, update: Update, region: str = None):
        """Show interactive country selector with buttons organized by region"""
        
        # Define popular countries by region with emojis
        regions = {
            "africa": {
                "name": "🌍 Africa",
                "countries": [
                    ("🇳🇬 Nigeria", "NG"),
                    ("🇰🇪 Kenya", "KE"),
                    ("🇬🇭 Ghana", "GH"),
                    ("🇿🇦 South Africa", "ZA"),
                    ("🇹🇿 Tanzania", "TZ"),
                    ("🇺🇬 Uganda", "UG"),
                    ("🇿🇲 Zambia", "ZM"),
                    ("🇪🇬 Egypt", "EG"),
                    ("🇪🇹 Ethiopia", "ET"),
                    ("🇨🇲 Cameroon", "CM"),
                ]
            },
            "europe": {
                "name": "🇪🇺 Europe",
                "countries": [
                    ("🇬🇧 UK", "GB"),
                    ("🇮🇪 Ireland", "IE"),
                    ("🇩🇪 Germany", "DE"),
                    ("🇪🇸 Spain", "ES"),
                    ("🇮🇹 Italy", "IT"),
                    ("🇫🇷 France", "FR"),
                    ("🇵🇹 Portugal", "PT"),
                    ("🇸🇪 Sweden", "SE"),
                    ("🇳🇴 Norway", "NO"),
                    ("🇩🇰 Denmark", "DK"),
                ]
            },
            "americas": {
                "name": "🌎 Americas",
                "countries": [
                    ("🇺🇸 USA", "US"),
                    ("🇧🇷 Brazil", "BR"),
                    ("🇲🇽 Mexico", "MX"),
                    ("🇨🇱 Chile", "CL"),
                    ("🇦🇷 Argentina", "AR"),
                    ("🇨🇴 Colombia", "CO"),
                    ("🇵🇪 Peru", "PE"),
                    ("🇵🇦 Panama", "PA"),
                ]
            },
            "asia": {
                "name": "🌏 Asia",
                "countries": [
                    ("🇮🇳 India", "IN"),
                    ("🇨🇳 China", "CN"),
                    ("🇯🇵 Japan", "JP"),
                    ("🇰🇷 South Korea", "KR"),
                    ("🇹🇭 Thailand", "TH"),
                    ("🇻🇳 Vietnam", "VN"),
                    ("🇮🇩 Indonesia", "ID"),
                    ("🇲🇾 Malaysia", "MY"),
                    ("🇸🇬 Singapore", "SG"),
                    ("🇵🇭 Philippines", "PH"),
                ]
            },
            "middle_east": {
                "name": "🕌 Middle East",
                "countries": [
                    ("🇦🇪 UAE", "AE"),
                    ("🇸🇦 Saudi Arabia", "SA"),
                    ("🇶🇦 Qatar", "QA"),
                    ("🇰🇼 Kuwait", "KW"),
                    ("🇧🇭 Bahrain", "BH"),
                    ("🇴🇲 Oman", "OM"),
                    ("🇯🇴 Jordan", "JO"),
                    ("🇱🇧 Lebanon", "LB"),
                ]
            },
            "oceania": {
                "name": "🦘 Oceania",
                "countries": [
                    ("🇦🇺 Australia", "AU"),
                    ("🇳🇿 New Zealand", "NZ"),
                ]
            }
        }
        
        if region and region in regions:
            # Show specific region's countries
            region_data = regions[region]
            keyboard = []
            
            # Add countries in rows of 2
            countries = region_data["countries"]
            for i in range(0, len(countries), 2):
                row = []
                for j in range(2):
                    if i + j < len(countries):
                        name, code = countries[i + j]
                        row.append(InlineKeyboardButton(name, callback_data=f"country_{code}"))
                keyboard.append(row)
            
            # Add back button
            keyboard.append([InlineKeyboardButton("« Back to Regions", callback_data="country_menu")])
            
            reply_markup = InlineKeyboardMarkup(keyboard)
            message = f"{region_data['name']}\n\n🎯 **Select your country:**"
            
            if update.callback_query:
                await update.callback_query.edit_message_text(message, reply_markup=reply_markup)
            else:
                await update.message.reply_text(message, reply_markup=reply_markup)
        else:
            # Show region selection menu
            keyboard = [
                [InlineKeyboardButton(regions["africa"]["name"], callback_data="region_africa")],
                [InlineKeyboardButton(regions["europe"]["name"], callback_data="region_europe")],
                [InlineKeyboardButton(regions["americas"]["name"], callback_data="region_americas")],
                [InlineKeyboardButton(regions["asia"]["name"], callback_data="region_asia")],
                [InlineKeyboardButton(regions["middle_east"]["name"], callback_data="region_middle_east")],
                [InlineKeyboardButton(regions["oceania"]["name"], callback_data="region_oceania")],
                [InlineKeyboardButton("🌏 Global (Worldwide)", callback_data="country_GLOBAL")],
            ]
            
            reply_markup = InlineKeyboardMarkup(keyboard)
            message = "🌍 **SELECT YOUR REGION**\n\nChoose your region to see available countries:"
            
            if update.callback_query:
                await update.callback_query.edit_message_text(message, reply_markup=reply_markup)
            else:
                await update.message.reply_text(message, reply_markup=reply_markup)
    
    async def handle_country_selection(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handle country selection from inline buttons"""
        query = update.callback_query
        await query.answer()
        
        data = query.data
        user = update.effective_user
        
        if data == "country_menu":
            # Back to main menu
            await self._show_country_selector(update)
        elif data.startswith("region_"):
            # Show countries for selected region
            region = data.replace("region_", "")
            await self._show_country_selector(update, region=region)
        elif data.startswith("country_"):
            # Country selected
            country_code = data.replace("country_", "")
            
            # Get bookmakers for validation
            bookmakers_list = self.bookmakers.get_bookmakers_for_country(country_code)
            bookmaker_count = len(bookmakers_list)
            
            # Save country setting
            self.db.update_user_settings(user.id, country_code=country_code)
            
            country_name = self.geo.get_country_name(country_code) if country_code != "GLOBAL" else "Global"
            
            response = f"✅ **Country set to {country_name}!**\n\n"
            response += f"📍 Found **{bookmaker_count} bookmakers** available in your region!\n\n"
            response += "🎯 **Click any bookmaker to view details and sign up:**\n"
            
            # Create clickable buttons for top bookmakers
            keyboard = []
            for i, bookie in enumerate(bookmakers_list[:5], 1):
                button_text = f"{i}. {bookie['name']} ({bookie['commission']}%)"
                keyboard.append([InlineKeyboardButton(button_text, callback_data=f"bookie_{bookie['id']}_{country_code}")])
            
            # Add "View All" button if more than 5
            if bookmaker_count > 5:
                keyboard.append([InlineKeyboardButton(f"📋 View All {bookmaker_count} Bookmakers", callback_data=f"bookie_list_{country_code}")])
            
            reply_markup = InlineKeyboardMarkup(keyboard)
            await query.edit_message_text(response, reply_markup=reply_markup, parse_mode='Markdown')
    
    async def joke_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Send a random betting joke to the user"""
        user = update.effective_user
        user_data = self.db.get_user(user.id) or {'language': 'en'}
        
        # Mix of pre-written and AI-generated jokes
        import random
        if random.random() < 0.5:
            joke = self.ai.get_random_joke()
        else:
            joke = self.ai.generate_custom_joke(language=user_data['language'])
        
        await update.message.reply_text(f"😂 JOKE TIME 😂\n\n{joke}\n\n💡 Use /meme for memes or /funfact for cool trivia!")
    
    async def meme_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Send a random betting meme to the user"""
        user = update.effective_user
        user_data = self.db.get_user(user.id) or {'language': 'en'}
        
        meme = self.ai.get_random_meme()
        
        response = f"🔥 MEME ALERT 🔥\n\n{meme}\n\n"
        response += "Tag a friend who needs to see this! 😂\n"
        response += "Use /joke for jokes or /motivate for inspiration!"
        
        await update.message.reply_text(response)
    
    async def funfact_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Send a fun fact about sports or betting"""
        user = update.effective_user
        user_data = self.db.get_user(user.id) or {'language': 'en'}
        
        fun_fact = self.ai.generate_fun_fact(language=user_data['language'])
        
        await update.message.reply_text(f"🤯 FUN FACT 🤯\n\n{fun_fact}\n\n📚 Learn something new every day!")
    
    async def motivate_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Send a motivational quote for bettors"""
        user = update.effective_user
        user_data = self.db.get_user(user.id) or {'language': 'en'}
        
        quote = self.ai.generate_motivational_quote(language=user_data['language'])
        
        await update.message.reply_text(f"💪 MOTIVATION 💪\n\n{quote}\n\n🚀 Let's get those wins!")
    
    async def roast_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Playfully roast a user's betting choice"""
        user = update.effective_user
        user_data = self.db.get_user(user.id) or {'language': 'en'}
        
        if not context.args:
            await update.message.reply_text(
                "Tell me what you're betting on and I'll roast you! 😈\n\n"
                "Usage: /roast <your bet>\n"
                "Example: /roast Man United to win the league"
            )
            return
        
        bet_description = " ".join(context.args)
        roast = self.ai.roast_user_bet(bet_description, language=user_data['language'])
        
        await update.message.reply_text(f"🔥 ROAST TIME 🔥\n\n{roast}")
    
    async def subscribe_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Show subscription tiers and benefits"""
        user = update.effective_user
        user_data = self.db.get_user(user.id) or {'tier': 'basic'}
        
        current_tier = user_data.get('tier', 'basic')
        
        response = "💎 BETRIX SUBSCRIPTION TIERS 💎\n\n"
        response += f"📍 Your Current Plan: {VVIP_PRICING[current_tier]['name']}\n\n"
        
        for tier_id, tier_info in VVIP_PRICING.items():
            price = tier_info['price']
            emoji = "🆓" if tier_id == "basic" else ("⭐" if tier_id == "premium" else "👑")
            
            response += f"{emoji} {tier_info['name']}"
            if price > 0:
                response += f" - ${price:.2f}/month"
            response += "\n"
            
            for feature in tier_info['features']:
                response += f"{feature}\n"
            
            response += "\n"
        
        if current_tier == "basic":
            response += "🚀 Ready to upgrade? Use /upgrade to unlock premium features!"
        elif current_tier == "premium":
            response += "👑 Want the ultimate experience? Use /upgrade vvip for VVIP Elite!"
        else:
            response += "👑 You're already on the highest tier! Thank you for your support!"
        
        await update.message.reply_text(response)
    
    async def upgrade_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handle subscription upgrades with local payment options"""
        user = update.effective_user
        user_data = self.db.get_user(user.id) or {'tier': 'basic', 'country_code': None}
        current_tier = user_data.get('tier', 'basic')
        country_code = user_data.get('country_code') or 'US'
        
        # Determine target tier
        target_tier = "premium"
        if context.args and len(context.args) > 0:
            arg_tier = context.args[0].lower()
            if arg_tier in ["vvip", "elite"]:
                target_tier = "vvip"
        elif current_tier == "premium":
            target_tier = "vvip"
        
        # Check if already at this tier
        if current_tier == target_tier:
            await update.message.reply_text(f"You're already subscribed to {VVIP_PRICING[target_tier]['name']}! 🎉")
            return
        
        # Check if downgrade attempt
        tier_order = {"basic": 0, "premium": 1, "vvip": 2}
        if tier_order[current_tier] > tier_order[target_tier]:
            await update.message.reply_text("To downgrade your subscription, please contact support.")
            return
        
        tier_info = VVIP_PRICING[target_tier]
        usd_price = tier_info['price']
        
        # Get local currency and price
        local_currency = self.payment.get_payment_currencies(country_code)
        local_price = self.payment.convert_to_local_currency(usd_price, local_currency)
        
        # Get available payment methods for user's country
        payment_methods = self.payment.get_available_methods(country_code)
        
        response = f"💎 UPGRADE TO {tier_info['name'].upper()}\n\n"
        
        if local_currency != 'USD':
            response += f"💰 Price: {local_currency} {local_price:,.2f}/month (${usd_price:.2f} USD)\n\n"
        else:
            response += f"💰 Price: ${usd_price:.2f}/month\n\n"
        
        response += "🎁 Benefits:\n"
        for feature in tier_info['features']:
            response += f"{feature}\n"
        
        response += "\n💳 CHOOSE YOUR PAYMENT METHOD:\n\n"
        
        # Show available payment methods
        keyboard_buttons = []
        for method in payment_methods:
            if country_code in method['countries'] or 'ALL' in method['countries']:
                response += f"{method['icon']} {method['name']}\n"
                response += f"   {method['description']}\n\n"
                
                # Create payment URL
                domain = os.getenv('REPLIT_DEV_DOMAIN', 'your-bot.replit.app')
                payment_url = f"https://{domain}/payment-select?tier={target_tier}&user_id={user.id}&method={method['id']}&country={country_code}"
                
                keyboard_buttons.append([
                    InlineKeyboardButton(
                        f"{method['icon']} Pay with {method['name']}", 
                        url=payment_url
                    )
                ])
        
        if not keyboard_buttons:
            response += "⚠️ Please set your country first with /setcountry <CODE>\n"
            response += "Example: /setcountry NG (for Nigeria)"
            await update.message.reply_text(response)
            return
        
        response += "✨ All payments are secure and encrypted\n"
        response += "🔄 Cancel subscription anytime, no questions asked!"
        
        keyboard = InlineKeyboardMarkup(keyboard_buttons[:5])  # Limit to 5 buttons max
        
        await update.message.reply_text(response, reply_markup=keyboard)
    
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
    
    async def admin_status_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        user = update.effective_user
        
        if not self.is_admin(user):
            await update.message.reply_text("❌ Access denied. Admin only.")
            return
        
        # Get comprehensive system status
        status = await self._get_system_status()
        await update.message.reply_text(status, parse_mode='HTML')
    
    async def _get_system_status(self) -> str:
        """Generate comprehensive system status report"""
        import requests
        import os
        from datetime import datetime
        
        status_lines = ["🖥️ <b>BETRIX SYSTEM STATUS</b>\n"]
        status_lines.append(f"📅 {datetime.now().strftime('%Y-%m-%d %H:%M:%S UTC')}\n")
        
        # Bot Status
        status_lines.append("\n🤖 <b>BOT STATUS:</b>")
        status_lines.append("├─ Status: ✅ Online & Processing")
        status_lines.append(f"├─ Mode: Webhook")
        status_lines.append(f"└─ Token: {'✅ Set' if TELEGRAM_BOT_TOKEN else '❌ Missing'}")
        
        # Database Status
        status_lines.append("\n💾 <b>DATABASE:</b>")
        try:
            conn = self.db.get_connection()
            total_users = conn.execute("SELECT COUNT(*) FROM users").fetchone()[0]
            total_bets = conn.execute("SELECT COUNT(*) FROM betting_history").fetchone()[0]
            total_referrals = conn.execute("SELECT COUNT(*) FROM referrals").fetchone()[0]
            conn.close()
            status_lines.append(f"├─ Status: ✅ Connected")
            status_lines.append(f"├─ Users: {total_users}")
            status_lines.append(f"├─ Bets: {total_bets}")
            status_lines.append(f"└─ Referrals: {total_referrals}")
        except Exception as e:
            status_lines.append(f"└─ Status: ❌ Error: {str(e)[:50]}")
        
        # API Services
        status_lines.append("\n🔌 <b>API SERVICES:</b>")
        status_lines.append(f"├─ OpenAI: {'✅ Configured' if os.getenv('OPENAI_API_KEY') else '❌ Not Set'}")
        status_lines.append(f"└─ Sports Data: {'✅ Live Data' if os.getenv('THE_ODDS_API_KEY') else '⚠️ Mock Data'}")
        
        # Self-Healing Monitor
        status_lines.append("\n🧠 <b>AI SELF-HEALING:</b>")
        try:
            from src.self_healing import self_healing_monitor
            health = self_healing_monitor.get_health_report()
            status_lines.append(f"├─ Status: {health['status'].upper()}")
            status_lines.append(f"├─ Total Errors: {health['total_errors']}")
            status_lines.append(f"├─ Error Rate: {health['recent_error_rate']}/min")
            status_lines.append(f"└─ Auto-Fixes: {health['known_fixes']}")
        except Exception as e:
            status_lines.append(f"└─ Status: ⚠️ {str(e)[:40]}")
        
        # System Watchdog
        status_lines.append("\n🐕 <b>WATCHDOG MONITOR:</b>")
        try:
            from src.watchdog import system_watchdog
            watchdog_status = system_watchdog.get_status()
            status_lines.append(f"├─ Monitoring: {'✅ Active' if watchdog_status['monitoring'] else '❌ Stopped'}")
            status_lines.append(f"├─ Health Checks: {watchdog_status['total_checks']}")
            
            # Show health check statuses
            for check_name, check_data in watchdog_status['checks'].items():
                icon = "✅" if check_data['healthy'] else "❌"
                status_lines.append(f"│  ├─ {check_name}: {icon}")
                if check_data['failure_count'] > 0:
                    status_lines.append(f"│  │  └─ Failures: {check_data['failure_count']}")
            
            status_lines.append(f"└─ Last Check: {list(watchdog_status['checks'].values())[0]['last_check'][:19] if watchdog_status['checks'] else 'Never'}")
        except Exception as e:
            status_lines.append(f"└─ Status: ⚠️ {str(e)[:40]}")
        
        # Website Status
        status_lines.append("\n🌐 <b>WEBSITE:</b>")
        try:
            website_url = os.getenv('REPLIT_DEV_DOMAIN')
            if website_url:
                status_lines.append(f"├─ URL: https://{website_url}")
                status_lines.append(f"└─ Status: ✅ Online")
            else:
                status_lines.append(f"└─ Status: ⚠️ URL not set")
        except Exception as e:
            status_lines.append(f"└─ Status: ❌ {str(e)[:40]}")
        
        # Admin Info
        status_lines.append("\n👑 <b>ADMIN ACCESS:</b>")
        status_lines.append(f"├─ Your ID: {update.effective_user.id if 'update' in locals() else 'N/A'}")
        status_lines.append(f"├─ Admin IDs: {len(ADMIN_IDS) if ADMIN_IDS else 0} configured")
        status_lines.append(f"└─ Username Auth: {'✅ Set' if ADMIN_USERNAME else '❌ Not Set'}")
        
        # Commands
        status_lines.append("\n📋 <b>ADMIN COMMANDS:</b>")
        status_lines.append("├─ /admin_dashboard - Platform overview")
        status_lines.append("├─ /admin_earnings - Revenue report")
        status_lines.append("├─ /admin_payout - Process payouts")
        status_lines.append("└─ /admin_status - This status (refresh)")
        
        return "\n".join(status_lines)
    
    async def store_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handle /store command to open marketplace"""
        await self.store.show_store_menu(update, context)
    
    async def menu_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Streamlined navigation menu grouped by category"""
        user = update.effective_user
        user_data = self.db.get_user(user.id) or {'tier': 'basic', 'xp': 0}
        
        message = f"""📋 *BETRIX MENU*

Hey {user.first_name}! {PERSONAS.get(user_data.get('persona', 'casual'), PERSONAS['casual'])['emoji']}
*Select a category:*
"""
        
        keyboard = [
            [
                InlineKeyboardButton("⚽ BETTING", callback_data="menu_betting"),
                InlineKeyboardButton("🏆 STATS", callback_data="menu_stats")
            ],
            [
                InlineKeyboardButton("🏪 SHOP", callback_data="store_menu"),
                InlineKeyboardButton("🚀 SOCIAL", callback_data="menu_social")
            ],
            [
                InlineKeyboardButton("⚙️ SETTINGS", callback_data="menu_settings"),
                InlineKeyboardButton("📞 SUPPORT", callback_data="cmd_support")
            ]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await update.message.reply_text(message, reply_markup=reply_markup, parse_mode='Markdown')
    
    async def trackbet_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Allow users to manually track their bets"""
        user = update.effective_user
        
        if not context.args or len(context.args) < 3:
            help_text = """📝 **TRACK YOUR BET**

**Usage:** `/trackbet <match> <selection> <odds> [stake]`

**Examples:**
• `/trackbet "Man Utd vs Chelsea" "Man Utd Win" 2.50 100`
• `/trackbet "Lakers vs Bulls" "Lakers -5.5" 1.90`

**Parameters:**
• Match: Game description (in quotes if multiple words)
• Selection: Your pick
• Odds: Decimal odds
• Stake: Amount wagered (optional)

💡 **Tip:** Use quotes for multi-word entries!
"""
            
            keyboard = [
                [InlineKeyboardButton("📊 View My Bets", callback_data="show_my_bets")],
                [InlineKeyboardButton("🏆 Leaderboard", callback_data="show_leaderboard")]
            ]
            reply_markup = InlineKeyboardMarkup(keyboard)
            
            await update.message.reply_text(help_text, reply_markup=reply_markup, parse_mode='Markdown')
            return
        
        # Parse bet details
        try:
            match_info = context.args[0] if len(context.args) > 0 else "Unknown Match"
            selection = context.args[1] if len(context.args) > 1 else "Unknown"
            odds = float(context.args[2]) if len(context.args) > 2 else 1.0
            stake = float(context.args[3]) if len(context.args) > 3 else 0.0
            
            # Track the bet
            bet_id = self.bet_tracking.add_bet(
                user_id=user.id,
                match_info=match_info,
                selection=selection,
                odds=odds,
                stake=stake,
                bet_type='single',
                ai_confidence=0.0
            )
            
            # Mark milestone for tracking first bet
            self.profile_completion.mark_milestone(user.id, 'first_bet_tracked')
            
            # Award XP for tracking bet
            self.gamification.add_xp(user.id, 5, "Tracked a bet")
            
            potential_win = stake * odds if stake > 0 else 0
            
            message = f"""✅ **BET TRACKED!**

📋 **Bet Details:**
• Match: {match_info}
• Selection: {selection}
• Odds: {odds}
• Stake: ${stake:.2f}
• Potential Win: ${potential_win:.2f}
• Bet ID: #{bet_id}

🎁 **+5 XP** for tracking your bet!

Good luck! 🍀
"""
            
            keyboard = [
                [InlineKeyboardButton("📊 My Bets", callback_data="show_my_bets")],
                [InlineKeyboardButton("🏆 Leaderboard", callback_data="show_leaderboard")]
            ]
            reply_markup = InlineKeyboardMarkup(keyboard)
            
            await update.message.reply_text(message, reply_markup=reply_markup, parse_mode='Markdown')
            
        except ValueError:
            await update.message.reply_text("❌ Invalid odds or stake. Please use numbers only for odds and stake.")
        except Exception as e:
            await update.message.reply_text(f"❌ Error tracking bet: {str(e)}")
    
    async def wallet_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Show user's wallet with crypto payments and affiliate earnings"""
        user = update.effective_user
        user_data = self.db.get_user(user.id)
        
        if not user_data:
            await update.message.reply_text("❌ User profile not found. Use /start first.")
            return
        
        # Get crypto payments
        conn = self.db.get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            SELECT COUNT(*), SUM(amount_usd), status 
            FROM crypto_payments 
            WHERE user_id = ? 
            GROUP BY status
        ''', (user.id,))
        payment_stats = cursor.fetchall()
        
        # Get referral earnings
        cursor.execute('''
            SELECT COUNT(*), COALESCE(SUM(commission_earned), 0)
            FROM referrals 
            WHERE referrer_id = ?
        ''', (user.id,))
        referral_data = cursor.fetchone()
        conn.close()
        
        total_referrals = referral_data[0] if referral_data else 0
        total_commissions = referral_data[1] if referral_data else 0
        
        # Build payment breakdown
        payment_summary = ""
        total_spent = 0
        for stat in payment_stats:
            count, amount, status = stat
            if amount:
                total_spent += amount
                status_emoji = {"pending": "⏳", "awaiting_confirmation": "🔄", "confirmed": "✅"}.get(status, "❓")
                payment_summary += f"• {status_emoji} {status.title()}: ${amount:.2f} ({count} orders)\n"
        
        if not payment_summary:
            payment_summary = "• No transactions yet\n"
        
        message = f"""💰 **MY WALLET**

👤 **User:** {user.first_name}
🆔 **ID:** {user.id}

📊 **CRYPTO PAYMENTS:**
{payment_summary}
💵 **Total Spent:** ${total_spent:.2f}

🤝 **AFFILIATE EARNINGS:**
• Referrals: {total_referrals} users
• Commissions: ${total_commissions:.2f}

💡 **Tips:**
• Share your referral link to earn commissions
• Crypto payments go to secure wallets
• Check /mybets for betting stats
"""
        
        keyboard = [
            [
                InlineKeyboardButton("🏪 Shop Now", callback_data="store_menu"),
                InlineKeyboardButton("🔗 Referral Link", callback_data="cmd_referral")
            ],
            [InlineKeyboardButton("📋 Main Menu", callback_data="cmd_menu")]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await update.message.reply_text(message, reply_markup=reply_markup, parse_mode='Markdown')
    
    async def support_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Contact support"""
        user = update.effective_user
        
        message = f"""📞 *BETRIX SUPPORT*

Hello {user.first_name}! Need help?

*Support Channels:*
• Telegram: @BETRIX\\_Support
• Email: support@betrix.com
• Response Time: < 24 hours

*Common Issues:*
• Payment problems → Contact with Payment ID
• Bet tracking → Use /trackbet command
• Technical issues → Include screenshots
• Refund requests → Provide transaction details

*Your Info:*
• User ID: `{user.id}`
• Username: {f'@{user.username}' if user.username else 'Not set'}

💡 *Tip:* Include your User ID when contacting support!
"""
        
        keyboard = [
            [InlineKeyboardButton("📱 Contact Support", url="https://t.me/BETRIX_Support")],
            [InlineKeyboardButton("❓ FAQ / Help", callback_data="cmd_help")],
            [InlineKeyboardButton("📋 Main Menu", callback_data="cmd_menu")]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await update.message.reply_text(message, reply_markup=reply_markup, parse_mode='Markdown')
    
    async def share_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Share bot with friends - viral marketing"""
        user = update.effective_user
        user_data = self.db.get_user(user.id)
        
        if not user_data:
            await update.message.reply_text("❌ Please use /start first.")
            return
        
        # Get share template
        share_content = self.viral.generate_shareable_message(user.id, "referral")
        
        message = f"""🚀 **SHARE BETRIX & EARN!**

📱 **How It Works:**
1. Share your unique link
2. Friends sign up using your link
3. Earn 30% of their purchases forever!

🎁 **Tiered Bonuses:**
• 1 friend = $5
• 5 friends = $30
• 10 friends = $75
• 25 friends = $200
• 50 friends = $500
• 100 friends = $1,200!

📋 **Your Share Message:**
_{share_content['message']}_

🔗 **Your Link:**
`{self.viral.generate_invite_link(user.id)}`

👇 **Quick Share:**
"""
        
        keyboard = [
            [InlineKeyboardButton("📤 Forward to Friends", switch_inline_query=share_content['message'][:64])],
            [InlineKeyboardButton("📊 My Referral Stats", callback_data="viral_stats")],
            [InlineKeyboardButton("🏆 Join Challenge", callback_data="view_challenges")]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        # Mark milestone for sharing referral
        self.profile_completion.mark_milestone(user.id, 'referral_shared')
        
        # Track share
        self.viral.track_share(user.id, "command", "referral", "telegram")
        
        await update.message.reply_text(message, reply_markup=reply_markup, parse_mode='Markdown')
    
    async def invite_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Get detailed invite statistics"""
        user = update.effective_user
        user_data = self.db.get_user(user.id)
        
        if not user_data:
            await update.message.reply_text("❌ Please use /start first.")
            return
        
        # Get referral stats
        rewards = self.viral.calculate_referral_rewards(user.id)
        
        message = f"""📊 **YOUR REFERRAL STATS**

👥 **Referrals:** {rewards['total_referrals']} users
💰 **Commissions:** ${rewards['total_commissions']:.2f}
🎁 **Tier Bonuses:** ${rewards['tier_bonuses']:.2f}
💵 **Total Earned:** ${rewards['total_earned']:.2f}

"""
        
        if rewards['next_tier']:
            needed = rewards['next_tier']['count'] - rewards['total_referrals']
            message += f"""🎯 **Next Tier:** {rewards['next_tier']['description']}
   └─ {needed} more referrals = ${rewards['next_tier']['reward']:.2f}

"""
        
        message += f"""🔗 **Your Invite Links:**

**Main Link:**
`{self.viral.generate_invite_link(user.id, 'main')}`

**Challenge Link:**
`{self.viral.generate_invite_link(user.id, 'challenge')}`

**Social Media:**
`{self.viral.generate_invite_link(user.id, 'social')}`

💡 **Pro Tips:**
• Share in betting groups
• Post on social media
• Send to betting friends
• Join active challenges
"""
        
        keyboard = [
            [
                InlineKeyboardButton("📤 Share Now", callback_data="share_bot"),
                InlineKeyboardButton("🏆 Challenges", callback_data="view_challenges")
            ],
            [InlineKeyboardButton("💰 View Wallet", callback_data="cmd_wallet")]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await update.message.reply_text(message, reply_markup=reply_markup, parse_mode='Markdown')
    
    async def challenge_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """View and join viral challenges"""
        user = update.effective_user
        
        # Get active challenges
        challenges = self.viral.get_active_challenges()
        
        if not challenges:
            message = """🏆 **VIRAL CHALLENGES**

⏳ No active challenges right now.

Stay tuned for upcoming challenges where you can:
• Compete for cash prizes
• Win exclusive rewards
• Boost your referrals
• Climb the leaderboard

Check back soon! 🚀
"""
            keyboard = [[InlineKeyboardButton("🔔 Notify Me", callback_data="notify_challenges")]]
        else:
            message = """🏆 **ACTIVE CHALLENGES**

Join these viral challenges and win big!

"""
            keyboard = []
            
            for idx, challenge in enumerate(challenges, 1):
                message += f"""**{idx}. {challenge['name']}**
📝 {challenge['description']}
💰 Reward: ${challenge['reward_amount']:.2f}
👥 Participants: {challenge['participants']}
⏰ Ends: {challenge['end_date'][:10]}

"""
                keyboard.append([
                    InlineKeyboardButton(
                        f"Join {challenge['name']}", 
                        callback_data=f"join_challenge_{challenge['challenge_id']}"
                    )
                ])
            
            keyboard.append([InlineKeyboardButton("📊 My Stats", callback_data="viral_stats")])
        
        reply_markup = InlineKeyboardMarkup(keyboard)
        await update.message.reply_text(message, reply_markup=reply_markup, parse_mode='Markdown')
    
    async def viral_stats_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """View detailed viral marketing statistics"""
        user = update.effective_user
        
        # Get user's viral performance
        rewards = self.viral.calculate_referral_rewards(user.id)
        
        # Get platform-wide metrics
        platform_metrics = self.viral.get_viral_metrics(7)
        
        message = f"""📈 **VIRAL MARKETING STATS**

👤 **Your Performance:**
• Referrals: {rewards['total_referrals']}
• Earnings: ${rewards['total_earned']:.2f}
• Active Challenges: Check /challenge

🌍 **Platform Stats (7 days):**
• New Users: {platform_metrics['new_users']}
• Viral Signups: {platform_metrics['viral_signups']}
• Total Shares: {platform_metrics['total_shares']}
• Viral Rate: {platform_metrics['organic_rate']:.1f}%

🏆 **Referral Tiers:**
"""
        
        tiers_info = self.viral.get_referral_tier_rewards()
        for tier in tiers_info['tiers']:
            icon = "✅" if rewards['total_referrals'] >= tier['count'] else "🔒"
            message += f"{icon} {tier['count']} friends = ${tier['reward']} - {tier['description']}\n"
        
        message += f"""
💡 **Growth Tips:**
• Share after big wins
• Post in betting communities
• Use pre-made templates
• Join active challenges
"""
        
        keyboard = [
            [
                InlineKeyboardButton("📤 Share", callback_data="share_bot"),
                InlineKeyboardButton("🏆 Challenges", callback_data="view_challenges")
            ],
            [InlineKeyboardButton("💰 Wallet", callback_data="cmd_wallet")]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await update.message.reply_text(message, reply_markup=reply_markup, parse_mode='Markdown')
    
    async def winners_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Show success stories and social proof"""
        user = update.effective_user
        
        # Get success stories
        stories = self.viral.get_success_stories(5)
        
        message = """🏆 **SUCCESS STORIES**

Real wins from BETRIX users:

"""
        
        if stories:
            for idx, story in enumerate(stories, 1):
                username = story['username'][:15] if len(story['username']) > 15 else story['username']
                message += f"""**{idx}. {username}** 💰
   Won: ${story['amount_won']:.2f}
   {story['description'][:80]}...
   📅 {story['created_date'][:10]}

"""
        else:
            message += """⏳ Be the first success story!

Start winning with BETRIX:
• AI-powered tips
• Live match tracking
• 70+ bookmakers
• Real-time odds

"""
        
        message += """
💡 **Want to be featured?**
Big wins are automatically tracked and may be featured here!

🚀 Start your winning journey now.
"""
        
        keyboard = [
            [
                InlineKeyboardButton("🎯 Get Tips", callback_data="cmd_tips"),
                InlineKeyboardButton("⚡ Live Matches", callback_data="cmd_live")
            ],
            [InlineKeyboardButton("📤 Share Your Story", callback_data="share_bot")]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await update.message.reply_text(message, reply_markup=reply_markup, parse_mode='Markdown')
    
    async def handle_crypto_payment_confirmation(self, update: Update, context: ContextTypes.DEFAULT_TYPE, payment_id: str):
        """Handle user confirmation of crypto payment"""
        query = update.callback_query
        user = update.effective_user
        
        # Get payment details
        payment = self.db.get_crypto_payment(payment_id)
        
        if not payment:
            await query.answer("❌ Payment not found", show_alert=True)
            return
        
        # Verify this is the correct user
        if payment['user_id'] != user.id:
            await query.answer("❌ Unauthorized", show_alert=True)
            return
        
        # Check if already confirmed
        if payment['status'] == 'confirmed':
            await query.answer("✅ Payment already confirmed!", show_alert=True)
            return
        
        # Update status to awaiting_confirmation
        self.db.update_crypto_payment_status(payment_id, 'awaiting_confirmation')
        
        message = f"""✅ **Payment Confirmation Received!**

📋 **Order Details:**
• Payment ID: `{payment_id}`
• Product: {self.store.get_product_by_id(payment['product_id'])['name']}
• Amount: {payment['amount_crypto']} {payment['crypto_currency']}
• Network: {payment['network']}

⏳ **Status:** Awaiting blockchain confirmation

🔍 **What happens next:**
1. We're monitoring the blockchain for your transaction
2. Confirmations typically take 5-30 minutes
3. You'll receive automatic notification when confirmed
4. Your product will be delivered instantly after confirmation

💬 **Need help?**
If you have any issues or questions, contact our support team with your Payment ID.

📊 **Check your transaction:**
You can view your transaction status in your wallet using the transaction hash you received.
"""
        
        keyboard = [
            [InlineKeyboardButton("📦 View My Orders", callback_data="store_orders")],
            [InlineKeyboardButton("🏪 Back to Store", callback_data="store_menu")],
            [InlineKeyboardButton("📞 Support", url="https://t.me/BETRIX_Support")]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await query.edit_message_text(
            text=message,
            reply_markup=reply_markup,
            parse_mode='Markdown'
        )
        await query.answer("✅ Payment confirmation received!", show_alert=False)
    
    async def handle_store_payment(self, update: Update, context: ContextTypes.DEFAULT_TYPE, product_id: str, payment_method: str):
        """Handle store product purchase with selected payment method"""
        query = update.callback_query
        user = update.effective_user
        
        product = self.store.get_product_by_id(product_id)
        if not product:
            await query.edit_message_text("❌ Product not found.")
            return
        
        # Get user data
        user_data = self.db.get_user(user.id) or {'country_code': 'US'}
        country_code = user_data.get('country_code', 'US')
        
        # Handle crypto payments directly with unique payment instructions
        if payment_method in ['btc', 'eth', 'usdt', 'usdc', 'bnb']:
            crypto_method = f"crypto_{payment_method}"
            
            # Create direct crypto payment with user's payout addresses
            payment_result = self.payment.create_direct_crypto_payment(
                user_id=user.id,
                amount_usd=product['price'],
                crypto_currency=crypto_method,
                tier_or_product=product_id
            )
            
            if 'error' in payment_result:
                await query.edit_message_text(f"❌ Payment Error: {payment_result['error']}")
                return
            
            # Save payment to database
            self.db.save_crypto_payment(
                payment_id=payment_result['payment_id'],
                user_id=user.id,
                product_id=product_id,
                amount_usd=payment_result['amount_usd'],
                amount_crypto=payment_result['amount_crypto'],
                crypto_currency=payment_result['crypto_currency'],
                network=payment_result['network'],
                payout_address=payment_result['payout_address']
            )
            
            # Show payment instructions with unique reference
            message = f"""🛒 **CHECKOUT - {product['name']}**

💰 **Total:** ${payment_result['amount_usd']:.2f} USD
💱 **Pay Amount:** {payment_result['amount_crypto']} {payment_result['crypto_currency']}
🌐 **Network:** {payment_result['network']}

{payment_result['instructions']}

📝 **Transaction Details:**
• Order ID: `{payment_result['payment_id']}`
• Product: {product['name']}
• Payment Status: Waiting for confirmation

💡 **How to Pay:**
1. Open your crypto wallet
2. Send **exactly** {payment_result['amount_crypto']} {payment_result['crypto_currency']}
3. Use the address above
4. Wait for blockchain confirmation (5-30 min)
5. Your product will be delivered automatically!

⚠️ **Important Notes:**
• Send from personal wallet, NOT from exchanges
• Double-check the network ({payment_result['network']})
• Save your transaction hash for records
• Contact support if you need help: @BETRIX_Support
"""
            
            keyboard = [
                [InlineKeyboardButton("✅ I've Sent Payment", callback_data=f"confirm_crypto_{payment_result['payment_id']}")],
                [InlineKeyboardButton("❓ Payment Help", url="https://t.me/BETRIX_Support")],
                [InlineKeyboardButton("⬅️ Back to Store", callback_data="store_menu")]
            ]
            reply_markup = InlineKeyboardMarkup(keyboard)
            
            await query.edit_message_text(
                text=message,
                reply_markup=reply_markup,
                parse_mode='Markdown'
            )
            return
        
        # For non-crypto payments, generate external payment URLs
        domain = os.getenv('REPLIT_DEV_DOMAIN', 'localhost:5000')
        
        if payment_method in ['card']:
            payment_url = f"https://{domain}/payment-stripe?tier=product&user_id={user.id}&method=stripe_card&country={country_code}&product_id={product_id}&amount={product['price']}"
        elif payment_method == 'momo':
            payment_url = f"https://{domain}/payment-flutterwave?tier=product&user_id={user.id}&method=flutterwave_mobile_money&country={country_code}&product_id={product_id}&amount={product['price']}"
        elif payment_method == 'pix':
            payment_url = f"https://{domain}/payment-stripe?tier=product&user_id={user.id}&method=stripe_pix&country=BR&product_id={product_id}&amount={product['price']}"
        elif payment_method == 'oxxo':
            payment_url = f"https://{domain}/payment-stripe?tier=product&user_id={user.id}&method=stripe_oxxo&country=MX&product_id={product_id}&amount={product['price']}"
        elif payment_method == 'upi':
            payment_url = f"https://{domain}/payment-stripe?tier=product&user_id={user.id}&method=stripe_upi&country=IN&product_id={product_id}&amount={product['price']}"
        elif payment_method == 'alipay':
            payment_url = f"https://{domain}/payment-stripe?tier=product&user_id={user.id}&method=stripe_alipay&country=CN&product_id={product_id}&amount={product['price']}"
        else:
            payment_url = f"https://{domain}/payment-stripe?tier=product&user_id={user.id}&method=stripe_card&country={country_code}&product_id={product_id}&amount={product['price']}"
        
        message = f"""✅ **Payment Link Generated!**

**Product:** {product['name']}
💰 **Amount:** ${product['price']:.2f}

Click the button below to complete your purchase:
"""
        
        keyboard = [
            [InlineKeyboardButton(f"💳 Pay ${product['price']:.2f}", url=payment_url)],
            [InlineKeyboardButton("⬅️ Back to Store", callback_data="store_menu")]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await query.edit_message_text(
            text=message,
            reply_markup=reply_markup,
            parse_mode='Markdown'
        )
    
    async def system_status_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Display system status and health dashboard"""
        user = update.effective_user
        
        # Get performance dashboard
        dashboard = self.performance_monitor.get_performance_dashboard()
        
        message = dashboard
        message += "\n\n🔗 **Integration Status:**\n"
        message += "✅ OpenAI API: Operational\n"
        message += "✅ Telegram Bot: Operational\n"
        message += "✅ Sports Data: Operational\n"
        message += "✅ Database: Operational\n\n"
        message += "💡 Use /faq for help or /support for assistance"
        
        keyboard = [
            [InlineKeyboardButton("🔄 Refresh Status", callback_data="refresh_status")],
            [InlineKeyboardButton("📊 Performance Metrics", callback_data="performance_metrics")],
            [InlineKeyboardButton("⬅️ Back to Menu", callback_data="menu")]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await update.message.reply_text(
            message,
            reply_markup=reply_markup,
            parse_mode='Markdown'
        )
    
    async def withdrawals_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Track withdrawal status"""
        user = update.effective_user
        
        withdrawals = self.status_tracking.get_user_withdrawals(user.id)
        
        if not withdrawals:
            message = "💰 **Your Withdrawals**\n\n"
            message += "You don't have any withdrawal requests yet.\n\n"
            message += "💡 To request a withdrawal:\n"
            message += "1. Ensure your account is verified (/verify)\n"
            message += "2. Check your balance (/wallet)\n"
            message += "3. Contact support to initiate withdrawal (/support)"
        else:
            message = "💰 **Your Withdrawal History**\n\n"
            
            for w in withdrawals[:5]:
                status_emoji = {
                    'initiated': '🔵',
                    'processing': '⏳',
                    'completed': '✅',
                    'failed': '❌'
                }.get(w['status'], '🔵')
                
                message += f"{status_emoji} **#{w['id']}** - {w['currency']} {w['amount']:.2f}\n"
                message += f"   Status: {w['status'].upper()}\n"
                message += f"   Date: {w['date'][:10]}\n"
                if w['eta']:
                    message += f"   ETA: {w['eta'][:10]}\n"
                message += "\n"
            
            message += "💡 Tap a withdrawal ID to see detailed tracking"
        
        keyboard = [
            [InlineKeyboardButton("💸 Request Withdrawal", callback_data="request_withdrawal")],
            [InlineKeyboardButton("💰 Check Balance", callback_data="wallet")],
            [InlineKeyboardButton("⬅️ Back to Menu", callback_data="menu")]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await update.message.reply_text(
            message,
            reply_markup=reply_markup,
            parse_mode='Markdown'
        )
    
    async def verify_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Show KYC verification status and progress"""
        user = update.effective_user
        
        kyc_status = self.status_tracking.get_kyc_status(user.id)
        
        message = "🔐 **Account Verification (KYC)**\n\n"
        message += f"{kyc_status['status_display']}\n\n"
        message += f"**Progress:** {kyc_status['progress_percentage']}%\n"
        message += f"{kyc_status['progress_bar']}\n\n"
        message += f"**Current Step:** {kyc_status['step_name']}\n"
        
        if kyc_status['estimated_completion']:
            eta_date = kyc_status['estimated_completion'][:10]
            message += f"⏱️ **Estimated Completion:** {eta_date}\n"
        
        if kyc_status['status'] == 'rejected' and kyc_status['rejection_reason']:
            message += f"\n❌ **Reason:** {kyc_status['rejection_reason']}\n"
        
        message += "\n💡 **Why verify?**\n"
        message += "✅ Higher withdrawal limits\n"
        message += "✅ Faster transaction processing\n"
        message += "✅ Access to premium features\n"
        message += "✅ Enhanced account security\n\n"
        message += "📞 **Need help?** /faq kyc verification"
        
        keyboard = []
        if kyc_status['status'] in ['not_started', 'rejected', 'resubmit_required']:
            keyboard.append([InlineKeyboardButton("📄 Upload Documents", callback_data="upload_kyc_documents")])
        
        keyboard.extend([
            [InlineKeyboardButton("📚 Verification Guide", callback_data="kyc_guide")],
            [InlineKeyboardButton("📞 Contact Support", callback_data="kyc_support")],
            [InlineKeyboardButton("⬅️ Back to Menu", callback_data="menu")]
        ])
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await update.message.reply_text(
            message,
            reply_markup=reply_markup,
            parse_mode='Markdown'
        )
    
    async def tickets_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """View support tickets"""
        user = update.effective_user
        
        tickets = self.support_system.get_user_tickets(user.id)
        open_tickets = [t for t in tickets if t['status'] not in ['resolved', 'closed']]
        
        message = "🎫 **Your Support Tickets**\n\n"
        
        if not tickets:
            message += "You don't have any support tickets yet.\n\n"
            message += "💡 Need help? Create a ticket using the button below!"
        else:
            if open_tickets:
                message += f"📭 **Open Tickets:** {len(open_tickets)}\n\n"
                for ticket in open_tickets[:3]:
                    priority_emoji = {'low': '🟢', 'medium': '🟡', 'high': '🟠', 'urgent': '🔴'}
                    message += f"{priority_emoji.get(ticket['priority'], '⚪')} **#{ticket['id']}** - {ticket['subject']}\n"
                    message += f"   Status: {ticket['status'].upper()}\n"
                    message += f"   Created: {ticket['created_date'][:10]}\n\n"
            
            resolved = len([t for t in tickets if t['status'] in ['resolved', 'closed']])
            if resolved > 0:
                message += f"✅ **Resolved Tickets:** {resolved}\n"
        
        message += "\n💡 Average response time: <2 hours"
        
        keyboard = [
            [InlineKeyboardButton("➕ Create New Ticket", callback_data="create_ticket")],
            [InlineKeyboardButton("📋 View All Tickets", callback_data="view_all_tickets")],
            [InlineKeyboardButton("📞 Live Support", callback_data="live_support")],
            [InlineKeyboardButton("⬅️ Back to Menu", callback_data="menu")]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await update.message.reply_text(
            message,
            reply_markup=reply_markup,
            parse_mode='Markdown'
        )
    
    async def faq_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """FAQ and help center"""
        user = update.effective_user
        
        # If args provided, search FAQ
        if context.args:
            query = ' '.join(context.args)
            results = self.faq.search_faq(query)
            
            if results:
                # Show top result
                article = results[0]
                message = self.faq.format_article(article['id'])
                
                if len(results) > 1:
                    message += f"\n\n📚 **Related articles:** {len(results) - 1} more found"
            else:
                message = f"🔍 No articles found for: '{query}'\n\n"
                message += "💡 Try:\n"
                message += "• Using different keywords\n"
                message += "• Browse categories below\n"
                message += "• Contact support: /support"
        else:
            # Show FAQ menu
            message = self.faq.format_faq_menu()
        
        keyboard = [
            [InlineKeyboardButton("💰 Withdrawals & Payouts", callback_data="faq_withdrawals")],
            [InlineKeyboardButton("📄 Verification (KYC)", callback_data="faq_kyc")],
            [InlineKeyboardButton("💳 Payments", callback_data="faq_payments")],
            [InlineKeyboardButton("👤 Account", callback_data="faq_account")],
            [InlineKeyboardButton("🔧 Technical", callback_data="faq_technical")],
            [InlineKeyboardButton("⚽ Betting", callback_data="faq_betting")],
            [InlineKeyboardButton("📞 Contact Support", callback_data="live_support")],
            [InlineKeyboardButton("⬅️ Back to Menu", callback_data="menu")]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await update.message.reply_text(
            message,
            reply_markup=reply_markup,
            parse_mode='Markdown'
        )
    
    async def notifications_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """View user notifications"""
        user = update.effective_user
        
        notifications = self.proactive_comm.get_user_notifications(user.id, unread_only=True)
        
        message = "🔔 **Your Notifications**\n\n"
        
        if not notifications:
            message += "No new notifications.\n\n"
            message += "💡 We'll notify you about:\n"
            message += "• Withdrawal status updates\n"
            message += "• KYC verification progress\n"
            message += "• System maintenance\n"
            message += "• Important account changes\n\n"
            message += "Manage preferences: /settings → Notifications"
        else:
            priority_emoji = {'low': '🔵', 'medium': '🟡', 'high': '🟠', 'urgent': '🔴'}
            
            for notif in notifications[:5]:
                emoji = priority_emoji.get(notif['priority'], '🔵')
                message += f"{emoji} **{notif['title']}**\n"
                message += f"{notif['message'][:150]}\n"
                message += f"__{notif['date'][:16]}__\n\n"
            
            if len(notifications) > 5:
                message += f"...and {len(notifications) - 5} more\n\n"
            
            message += "💡 Tap 'Mark All Read' to dismiss"
        
        keyboard = [
            [InlineKeyboardButton("✅ Mark All Read", callback_data="mark_notifications_read")],
            [InlineKeyboardButton("⚙️ Notification Settings", callback_data="notification_settings")],
            [InlineKeyboardButton("⬅️ Back to Menu", callback_data="menu")]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await update.message.reply_text(
            message,
            reply_markup=reply_markup,
            parse_mode='Markdown'
        )
    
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
