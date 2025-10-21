# BETRIX Bot - Command Testing Checklist

##  Commands Status

### ✅ VERIFIED WORKING
- [x] All database tables exist
- [x] All command handlers registered
- [x] Bot initializes successfully
- [x] Webhook is active

### 🔄 COMMANDS TO TEST

#### 1. CORE COMMANDS (Critical - Test First)
- [ ] `/start` - Onboarding flow (language → country → persona)
- [ ] `/menu` - Main navigation menu  
- [ ] `/help` - Command list with buttons

#### 2. BETTING COMMANDS (High Priority)
- [ ] `/live` - Live matches with odds
- [ ] `/upcoming` - Upcoming matches
- [ ] `/tips` - AI betting tips
- [ ] `/analyze` - Match analysis
- [ ] `/bookmakers` - Bookmaker list by country
- [ ] `/trackbet` - Track bet form

#### 3. GAMIFICATION COMMANDS (Medium Priority)
- [ ] `/profile` - User profile with stats
- [ ] `/leaderboard` - Top users ranking
- [ ] `/achievements` - Badge collection
- [ ] `/mybets` - Bet history
- [ ] `/ai_stats` - AI performance metrics

#### 4. SETTINGS COMMANDS (Medium Priority)
- [ ] `/persona` - Change AI personality
- [ ] `/language` - Change language
- [ ] `/setcountry` - Set country
- [ ] `/settings` - All settings menu

#### 5. VIRAL/SOCIAL COMMANDS (Medium Priority)
- [ ] `/referral` - Referral link and stats
- [ ] `/share` - Share content
- [ ] `/invite` - Invite friends
- [ ] `/challenge` - Active challenges
- [ ] `/mystats` - Viral stats
- [ ] `/winners` - Success stories

#### 6. FINANCIAL COMMANDS (Medium Priority)
- [ ] `/wallet` - Earnings dashboard
- [ ] `/subscribe` - Subscription plans
- [ ] `/upgrade` - Upgrade account
- [ ] `/store` - Marketplace products

#### 7. FUN COMMANDS (Low Priority)
- [ ] `/joke` - Betting joke
- [ ] `/meme` - Betting meme  
- [ ] `/funfact` - Sports fact
- [ ] `/motivate` - Motivation quote
- [ ] `/roast` - Playful roast

#### 8. OTHER COMMANDS (Low Priority)
- [ ] `/support` - Support information
- [ ] `/stats` - User statistics

---

## Testing Method

I'll now monitor the bot logs in real-time. For each command:

1. **Send command to bot** via Telegram
2. **Monitor logs** for errors
3. **Check response** matches expected behavior
4. **Mark status** as working ✅ or broken ❌
5. **Fix immediately** if broken

---

## Known Issues Found:
(Will be populated as we test)

