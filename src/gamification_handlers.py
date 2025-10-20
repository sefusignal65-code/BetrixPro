from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ContextTypes
from datetime import datetime, timedelta

class GamificationHandlers:
    """Telegram bot handlers for gamification features"""
    
    def __init__(self, db, gamification_service, bet_tracking_service, ai_stats_service):
        self.db = db
        self.gamification = gamification_service
        self.bet_tracking = bet_tracking_service
        self.ai_stats = ai_stats_service
    
    async def leaderboard_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Show leaderboard"""
        user = update.effective_user
        
        # Get leaderboard
        leaders = self.gamification.get_leaderboard(time_period="week", limit=10)
        
        # Get user's rank
        user_stats = self.gamification.get_user_stats(user.id)
        user_rank = user_stats.get("rank", "N/A") if user_stats else "N/A"
        
        message = "🏆 **TOP WINNERS THIS WEEK**\n\n"
        
        for leader in leaders:
            emoji_prefix = ""
            if leader["rank"] == 1:
                emoji_prefix = "🥇 "
            elif leader["rank"] == 2:
                emoji_prefix = "🥈 "
            elif leader["rank"] == 3:
                emoji_prefix = "🥉 "
            
            streak_emoji = "🔥" if leader["current_streak"] >= 5 else ""
            
            message += f"{emoji_prefix}**#{leader['rank']} @{leader['username']}**\n"
            message += f"   {streak_emoji} {leader['current_streak']} WIN STREAK\n"
            message += f"   💰 Profit: ${leader['profit']:.2f} | Win Rate: {leader['win_rate']:.1f}%\n"
            message += f"   {leader['level']['emoji']} {leader['level']['name']} (Level {leader['level']['level']})\n\n"
        
        message += f"\n📊 **YOUR RANK:** #{user_rank}\n"
        if user_stats:
            message += f"   🎯 {user_stats['total_wins']} wins | ${user_stats['total_profit']:.2f} profit\n"
            message += f"   🔥 Current Streak: {user_stats['current_streak']}\n"
        
        message += "\n⏰ Updates every hour | Compete for top spot!"
        
        keyboard = [
            [InlineKeyboardButton("🏅 My Achievements", callback_data="show_achievements")],
            [InlineKeyboardButton("📊 My Stats", callback_data="show_profile")],
            [InlineKeyboardButton("🔄 Refresh", callback_data="refresh_leaderboard")]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await update.message.reply_text(
            text=message,
            reply_markup=reply_markup,
            parse_mode='Markdown'
        )
    
    async def achievements_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Show user achievements"""
        user = update.effective_user
        stats = self.gamification.get_user_stats(user.id)
        
        if not stats:
            await update.message.reply_text("❌ No stats found. Start betting to unlock achievements!")
            return
        
        message = f"🏅 **YOUR ACHIEVEMENTS**\n\n"
        message += f"{stats['level']['emoji']} **Level {stats['level']['level']}: {stats['level']['name']}**\n"
        message += f"✨ XP: {stats['total_xp']:,}\n"
        message += f"💎 Points: {stats['points']:,}\n\n"
        
        # Show unlocked achievements
        unlocked_count = len(stats['achievements'])
        total_achievements = len(self.gamification.achievements)
        
        message += f"**UNLOCKED: {unlocked_count}/{total_achievements}**\n\n"
        
        if stats['achievements']:
            for achievement_id, unlocked_at in stats['achievements'][:5]:
                achievement = self.gamification.achievements.get(achievement_id)
                if achievement:
                    message += f"{achievement['emoji']} **{achievement['name']}**\n"
                    message += f"   {achievement['description']}\n"
                    message += f"   💰 {achievement['points']} points | ✨ {achievement['xp']} XP\n\n"
        
        # Show next achievements to unlock
        message += "\n**🎯 NEXT MILESTONES:**\n"
        
        for achievement_id, achievement in list(self.gamification.achievements.items())[:3]:
            if not any(a[0] == achievement_id for a in stats['achievements']):
                message += f"{achievement['emoji']} {achievement['name']}\n"
                message += f"   {achievement['description']}\n"
                message += f"   🎁 {achievement['points']} points reward\n\n"
        
        keyboard = [
            [InlineKeyboardButton("🏆 Leaderboard", callback_data="show_leaderboard")],
            [InlineKeyboardButton("📊 Full Stats", callback_data="show_profile")]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await update.message.reply_text(
            text=message,
            reply_markup=reply_markup,
            parse_mode='Markdown'
        )
    
    async def mybets_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Show user's active bets"""
        user = update.effective_user
        
        # Get active bets
        active_bets = self.bet_tracking.get_active_bets(user.id)
        summary = self.bet_tracking.get_user_bet_summary(user.id)
        
        message = "📊 **YOUR ACTIVE BETS** (Live Updates)\n\n"
        
        if active_bets:
            for bet in active_bets:
                # Parse match time
                match_time = datetime.fromisoformat(bet['match_start_time'])
                now = datetime.now()
                
                if match_time > now:
                    # Upcoming
                    time_until = match_time - now
                    hours = int(time_until.total_seconds() // 3600)
                    minutes = int((time_until.total_seconds() % 3600) // 60)
                    time_str = f"Starts in {hours}h {minutes}m"
                    status_emoji = "⏰"
                else:
                    # Live or finished
                    time_str = bet.get('current_score', 'Live')
                    status_emoji = "🟢" if bet['status'] == 'live' else "⏰"
                
                message += f"{status_emoji} **{time_str}**\n"
                message += f"   {bet['match_info']}\n"
                message += f"   🎯 {bet['selection']} @ {bet['odds']:.2f}\n"
                message += f"   💰 Stake: ${bet['stake']:.2f} → Win: ${bet['potential_win']:.2f}\n"
                message += f"   🤖 AI Confidence: {bet['ai_confidence']:.0f}%\n\n"
        else:
            message += "No active bets. Get tips with /tips!\n\n"
        
        # Summary
        message += f"**📈 SUMMARY:**\n"
        message += f"├─ Active Bets: {summary['active_bets']}\n"
        message += f"├─ Total at Risk: ${summary['active_stake']:.2f}\n"
        message += f"├─ Potential Return: ${summary['active_potential']:.2f}\n"
        message += f"└─ Expected Profit: +${summary['active_potential'] - summary['active_stake']:.2f}\n\n"
        
        message += "⏰ Live scores update every 5 minutes"
        
        keyboard = [
            [InlineKeyboardButton("📜 Bet History", callback_data="show_bet_history")],
            [InlineKeyboardButton("🎯 Get New Tips", callback_data="get_tips")],
            [InlineKeyboardButton("🔄 Refresh", callback_data="refresh_bets")]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await update.message.reply_text(
            text=message,
            reply_markup=reply_markup,
            parse_mode='Markdown'
        )
    
    async def ai_stats_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Show AI performance transparency dashboard"""
        stats = self.ai_stats.get_performance_stats(days=30)
        high_conf_stats = self.ai_stats.get_high_confidence_performance(min_confidence=85, days=30)
        
        message = "🤖 **BETRIX AI PERFORMANCE** (Live)\n\n"
        message += "📊 **Last 30 Days:**\n"
        message += f"├─ Total Tips: {stats['total_predictions']:,} predictions\n"
        message += f"├─ ✅ Wins: {stats['wins']:,} ({stats['win_rate']:.1f}% accuracy)\n"
        message += f"├─ ❌ Losses: {stats['losses']:,}\n"
        message += f"├─ 💰 Avg Odds: {stats['avg_odds']:.2f}\n"
        message += f"├─ 📈 ROI: {stats['roi']:+.1f}% for Premium users\n"
        message += f"└─ 💵 Profits Generated: ${stats['total_profit']:,.2f}\n\n"
        
        # Current streak
        if stats['current_streak'] > 0:
            streak_type = "🔥 WIN" if stats['streak_type'] == 'won' else "📉 LOSS"
            message += f"**{streak_type} STREAK: {stats['current_streak']}**\n\n"
        
        # High confidence performance
        message += f"🎯 **High Confidence Tips (85%+):**\n"
        message += f"├─ Total: {high_conf_stats['total_predictions']} tips\n"
        message += f"├─ Win Rate: {high_conf_stats['win_rate']:.1f}%\n"
        message += f"└─ Avg Confidence: {high_conf_stats['avg_confidence']:.1f}%\n\n"
        
        message += "✨ **This isn't guessing - it's data science!**\n"
        message += "Updated: Just now\n"
        
        keyboard = [
            [InlineKeyboardButton("🎯 Get Today's Tips", callback_data="get_tips")],
            [InlineKeyboardButton("📊 Performance by Sport", callback_data="ai_stats_by_sport")],
            [InlineKeyboardButton("🔄 Refresh", callback_data="refresh_ai_stats")]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await update.message.reply_text(
            text=message,
            reply_markup=reply_markup,
            parse_mode='Markdown'
        )
    
    async def profile_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Show complete user profile"""
        user = update.effective_user
        stats = self.gamification.get_user_stats(user.id)
        bet_summary = self.bet_tracking.get_user_bet_summary(user.id)
        
        if not stats:
            await update.message.reply_text("❌ No profile found. Start using BETRIX!")
            return
        
        message = f"👤 **YOUR BETRIX PROFILE**\n\n"
        
        # Level and Progress
        level = stats['level']
        next_level = stats['next_level']
        message += f"{level['emoji']} **Level {level['level']}: {level['name']}**\n"
        
        if next_level:
            xp_needed = next_level['min_xp'] - stats['total_xp']
            message += f"📊 XP: {stats['total_xp']:,} / {next_level['min_xp']:,}\n"
            message += f"⏫ Next: {next_level['emoji']} {next_level['name']} ({xp_needed:,} XP away)\n\n"
        else:
            message += f"📊 XP: {stats['total_xp']:,} (MAX LEVEL!)\n\n"
        
        # Points and Rank
        message += f"💎 **Points:** {stats['points']:,}\n"
        message += f"🏆 **Global Rank:** #{stats['rank']}\n\n"
        
        # Betting Stats
        message += "**📊 BETTING STATS:**\n"
        message += f"├─ Total Bets: {bet_summary['total_bets']}\n"
        message += f"├─ Wins: {bet_summary['won_bets']} ({bet_summary['win_rate']:.1f}%)\n"
        message += f"├─ Total Staked: ${bet_summary['total_staked']:.2f}\n"
        message += f"├─ Total Won: ${bet_summary['total_won']:.2f}\n"
        message += f"└─ Net Profit: ${bet_summary['net_profit']:+.2f}\n\n"
        
        # Streaks
        message += "**🔥 STREAKS:**\n"
        message += f"├─ Current: {stats['current_streak']} wins\n"
        message += f"└─ Best Ever: {stats['best_streak']} wins\n\n"
        
        # Achievements
        unlocked = len(stats['achievements'])
        total = len(self.gamification.achievements)
        message += f"**🏅 ACHIEVEMENTS:** {unlocked}/{total} unlocked\n"
        
        keyboard = [
            [InlineKeyboardButton("🏅 View Achievements", callback_data="show_achievements")],
            [InlineKeyboardButton("🏆 Leaderboard", callback_data="show_leaderboard")],
            [InlineKeyboardButton("📊 My Bets", callback_data="show_my_bets")]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await update.message.reply_text(
            text=message,
            reply_markup=reply_markup,
            parse_mode='Markdown'
        )
    
    async def handle_achievement_unlocked(self, update: Update, context: ContextTypes.DEFAULT_TYPE, achievement: dict):
        """Send achievement unlocked notification"""
        user = update.effective_user
        
        message = f"🎉 **ACHIEVEMENT UNLOCKED!**\n\n"
        message += f"{achievement['emoji']} **{achievement['name']}**\n"
        message += f"{achievement['description']}\n\n"
        message += f"**Rewards:**\n"
        message += f"├─ 💰 {achievement['points']} bonus points (${achievement['points']/100:.2f} credit)\n"
        message += f"├─ 🎖️ Exclusive badge on leaderboard\n"
        
        if achievement.get('discount', 0) > 0:
            message += f"├─ 🎁 {achievement['discount']}% off your next purchase\n"
        
        message += f"└─ 📈 +{achievement['xp']} XP\n\n"
        
        if 'special_reward' in achievement:
            message += f"🎁 **SPECIAL BONUS:** {achievement['special_reward']}\n\n"
        
        message += f"Keep going! More achievements await 🚀"
        
        keyboard = [
            [InlineKeyboardButton("🏅 View All Achievements", callback_data="show_achievements")],
            [InlineKeyboardButton("💎 Use Points", callback_data="store_menu")]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await context.bot.send_message(
            chat_id=user.id,
            text=message,
            reply_markup=reply_markup,
            parse_mode='Markdown'
        )
