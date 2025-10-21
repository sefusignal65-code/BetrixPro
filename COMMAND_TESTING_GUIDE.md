# BETRIX Bot Command Testing Guide

## Bot Info
- **Username:** @betrixxxx_bot
- **Link:** https://t.me/betrixxxx_bot
- **Status:** ✅ Online and ready

---

## Testing Instructions

Send each command to the bot and verify the response. Mark ✅ if working, ❌ if broken.

---

### 1. CORE COMMANDS (Priority: HIGH)

| Command | Expected Response | Status |
|---------|-------------------|--------|
| `/start` | 3-step onboarding: Language → Country → Persona, then welcome message | ⏳ |
| `/menu` | Main navigation menu with categories (Betting, Stats, Shop, Social, Settings) | ⏳ |
| `/help` | Comprehensive help guide with all features and commands | ⏳ |

---

### 2. BETTING COMMANDS (Priority: HIGH)

| Command | Expected Response | Status |
|---------|-------------------|--------|
| `/live` | List of live matches with odds | ⏳ |
| `/upcoming` | Upcoming matches in next 24 hours | ⏳ |
| `/tips` | AI-generated betting tips | ⏳ |
| `/analyze [match]` | Deep analysis of specific match | ⏳ |
| `/bookmakers` | List of recommended bookmakers for your country | ⏳ |
| `/trackbet` | Track your betting performance | ⏳ |

---

### 3. GAMIFICATION COMMANDS (Priority: MEDIUM)

| Command | Expected Response | Status |
|---------|-------------------|--------|
| `/profile` | Your stats, level, XP, achievements | ⏳ |
| `/leaderboard` | Top users by XP | ⏳ |
| `/achievements` | Your unlocked badges and achievements | ⏳ |
| `/mybets` | Your betting history and results | ⏳ |
| `/ai_stats` | AI tip performance statistics | ⏳ |

---

### 4. SETTINGS COMMANDS (Priority: MEDIUM)

| Command | Expected Response | Status |
|---------|-------------------|--------|
| `/persona` | Change AI personality (Casual/Expert/Meme Lord) | ⏳ |
| `/language` | Change language (EN/ES/PT/FR) | ⏳ |
| `/setcountry` | Set your country for bookmaker recommendations | ⏳ |
| `/settings` | Settings menu with all options | ⏳ |

---

### 5. VIRAL/SOCIAL COMMANDS (Priority: MEDIUM)

| Command | Expected Response | Status |
|---------|-------------------|--------|
| `/referral` | Your referral link and stats | ⏳ |
| `/share` | Share bot with friends | ⏳ |
| `/invite` | Invite friends to join | ⏳ |
| `/challenge` | View active viral challenges | ⏳ |
| `/mystats` | Your viral marketing statistics | ⏳ |
| `/winners` | Challenge winners and leaderboard | ⏳ |

---

### 6. FINANCIAL COMMANDS (Priority: MEDIUM)

| Command | Expected Response | Status |
|---------|-------------------|--------|
| `/wallet` | Your earnings and referral commissions | ⏳ |
| `/subscribe` | Subscribe to Premium/VVIP tiers | ⏳ |
| `/upgrade` | Upgrade your subscription | ⏳ |
| `/store` | BETRIX marketplace (7 premium products) | ⏳ |

---

### 7. FUN COMMANDS (Priority: LOW)

| Command | Expected Response | Status |
|---------|-------------------|--------|
| `/joke` | Random betting joke | ⏳ |
| `/meme` | Betting meme | ⏳ |
| `/funfact` | Interesting sports fact | ⏳ |
| `/motivate` | Motivational message | ⏳ |
| `/roast` | Playful roast | ⏳ |

---

### 8. OTHER COMMANDS (Priority: LOW)

| Command | Expected Response | Status |
|---------|-------------------|--------|
| `/support` | Support contact information | ⏳ |
| `/stats` | Your overall statistics | ⏳ |

---

## How to Test:

1. Open Telegram app
2. Search for `@betrixxxx_bot` or click: https://t.me/betrixxxx_bot
3. Send each command one by one
4. Check if the response matches the expected behavior
5. Note any errors, bugs, or missing features
6. Report back which commands have issues

---

## Common Issues to Look For:

- ❌ No response (command not working)
- ❌ Error messages
- ❌ Broken buttons/keyboards
- ❌ Incorrect formatting (broken Markdown)
- ❌ Missing data (empty lists, no matches)
- ❌ Wrong language responses
- ❌ Timeouts

---

**Start with /start command and work through the list systematically!**
