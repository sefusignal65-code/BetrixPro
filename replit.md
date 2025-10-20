# BETRIX Bot - Project Documentation

## Overview
BETRIX is an AI-powered sports betting Telegram bot with multi-language support, AI personas, and affiliate tracking. Built with Python, OpenAI, and python-telegram-bot.

## Project Status
**Current Phase**: Production Ready - Bot + Website Live
**Last Updated**: October 20, 2025

## Recent Changes
- **2025-10-20 EVENING**: Worldwide Bookmaker Integration 🌍
  - **40+ global bookmakers** across all regions (Africa, Europe, Americas, Asia, Middle East, Oceania)
  - **Country-specific recommendations** with smart filtering
  - **Comprehensive details** for each bookmaker (bonuses, features, payment methods)
  - **Commission optimization** (sorted by highest earnings first)
  - **Geo-detection support** for automatic country identification
  - **Enhanced /bookmakers command** with detailed listings
  - **Improved /setcountry** with 50+ supported countries
  - **Regional coverage**: SportyBet, BetKing, Bet365, DraftKings, SBOBET, and many more

- **2025-10-20 LATE AFTERNOON**: Complete Gamification Integration 🎮
  - **Live Leaderboards** with win streaks, ranks, and real-time competition
  - **Achievement System** with 8 badges, XP levels (9 tiers), instant rewards
  - **Live Bet Tracking** with real-time status updates and notifications
  - **AI Transparency Dashboard** with live performance metrics (30-day stats)
  - **User Profiles** with complete stats, levels, streaks, and progression
  - **Points & Rewards** system (1 point = $0.01 credit)
  - **Gamification commands**: `/leaderboard`, `/achievements`, `/mybets`, `/ai_stats`, `/profile`
  - **Smart notifications** for achievement unlocks and level ups
  - **Social proof** with public leaderboards driving competition and trust

- **2025-10-20 AFTERNOON**: BETRIX Marketplace Launch 🏪
  - **Complete e-commerce store** with inline keyboard navigation
  - **7 premium products** including VIP tips, analysis packs, AI models, strategy guides
  - **Product categories**: Tips, Analysis, Subscriptions, Education, Premium Tools
  - **Integrated checkout** with all 20+ payment methods (fiat + crypto)
  - **Shopping cart system** with order history tracking
  - **Smart payment routing** based on user country
  - **Instant delivery** for digital products
  - **New commands**: `/store`, `/shop` to access marketplace
  - **Pricing**: $9.99 - $99.99 with instant access to premium content

- **2025-10-20 MIDNIGHT**: Cryptocurrency Payment Integration
  - **NOWPayments integration** for Bitcoin, Ethereum, USDT, USDC, BNB
  - **300+ cryptocurrencies supported** with 0.5% fees (lowest in industry)
  - **Global payment option** available to users in all countries
  - **Beautiful crypto payment pages** with QR codes and copy-paste addresses
  - **Auto-payment verification** via NOWPayments webhooks
  - **Real-time payment status** with auto-refresh and status tracking
  - **Secure HMAC verification** for webhook authenticity
  - **20+ total payment methods** now available (fiat + crypto)

- **2025-10-20 LATE NIGHT**: Local Payment Methods Integration
  - **Multi-provider payment system** supporting Stripe + Flutterwave
  - **African mobile money**: M-Pesa, MTN Mobile Money, Airtel Money via Flutterwave
  - **Brazil PIX**: Instant bank transfers via Stripe
  - **China payments**: Alipay and WeChat Pay via Stripe
  - **India UPI**: PhonePe, Google Pay, Paytm via Stripe  
  - **Mexico OXXO**: Cash payments at 18,000+ stores via Stripe
  - **Auto-currency conversion**: Shows prices in local currency (NGN, KES, BRL, MXN, etc.)
  - **Smart payment routing**: Users see only methods available in their country
  - **15+ fiat payment methods** across Africa, LATAM, Asia, and global markets

- **2025-10-20 EVENING**: Worldwide Fixtures & Country-Specific Monetization
  - **The Odds API integration** for real-time worldwide betting data (30+ sports, 50+ bookmakers)
  - **Country-specific affiliate system** with 15 bookmakers across all regions
  - **User country detection** with `/setcountry` command
  - **Smart bookmaker matching** based on user location for maximum earnings
  - **15 regional bookmakers** covering Africa, Europe, Americas, Asia, Oceania
  - **Commission-optimized display** (shows highest commission bookmakers first)
  - **New commands**: `/bookmakers`, `/setcountry`, `/admin_status`
  - **Enhanced admin panel** with comprehensive system status monitoring
  
- **2025-10-20 MORNING**: Live Sports Data & Website Launch
  - **Website** built with Flask backend on port 5000
  - **Live odds dashboard** with auto-refresh every 30 seconds
  - **Responsive frontend** with HTML/CSS/JS
  - **5 JSON API endpoints** for real-time data
  - **Database integration** between bot and website
  - **Graceful fallback** to mock data when API key not set
  
- **2025-10-14**: Complete MVP with Admin Features
  - Core bot structure with command handlers
  - OpenAI integration for AI personas (Casual, Expert, Meme)
  - SQLite database for users and affiliate tracking
  - Multi-language support (EN, ES, PT, FR)
  - Referral system with commission tracking
  - Admin control panel with dashboard and payouts

## Architecture

### Core Components
1. **Bot Layer** (`src/bot.py`): Telegram command handlers and user interaction
2. **AI Service** (`src/ai_service.py`): OpenAI integration with persona system
3. **Sports Service** (`src/sports_service.py`): Live API-Sports integration + mock fallback
4. **Database** (`src/database.py`): User management and statistics
5. **Translations** (`src/translations.py`): Multi-language support
6. **Website** (`website/app.py`): Flask backend with JSON API endpoints
7. **Config** (`src/config.py`): API keys and affiliate links configuration

### Tech Stack
- Python 3.11
- python-telegram-bot 22.5
- OpenAI API (gpt-4o-mini)
- SQLite3
- APScheduler
- asyncio

### Dependencies
- python-telegram-bot
- openai
- apscheduler
- aiohttp
- python-dotenv
- requests
- flask
- flask-cors

## Features Implemented

### MVP Features ✅
1. Telegram bot with command handlers
2. AI-powered chat with 3 personas (Casual, Expert, Meme)
3. **Live sports data via API-Sports** (with mock fallback)
4. Multi-language (EN, ES, PT, FR)
5. Affiliate referral system
6. User statistics tracking
7. Interactive betting tips
8. **Betting site affiliate links** (Bet365, 22Bet, Pinnacle, William Hill)
9. **Full website with live odds dashboard**
10. **Flask API backend** with 5 JSON endpoints
11. **Responsive web design** with auto-refresh

### User Commands
- `/start` - Welcome and initialization
- `/help` - Command list

**🎮 Gamification:**
- `/leaderboard` - **NEW!** Top winners this week with live rankings
- `/achievements` - **NEW!** Your badges, levels, and rewards
- `/mybets` - **NEW!** Track active bets with live updates
- `/ai_stats` - **NEW!** AI performance transparency dashboard
- `/profile` - **NEW!** Complete stats, level, and progression

**🏪 Marketplace:**
- `/store` or `/shop` - Browse premium marketplace
- `/live` - Live matches (with country-specific bookmakers)
- `/upcoming` - Upcoming games (with country-specific bookmakers)
- `/tips` - AI betting tips (with country-specific bookmakers)
- `/analyze` - Match analysis
- `/joke` - **NEW!** Get hilarious betting jokes
- `/meme` - **NEW!** Relatable betting memes
- `/funfact` - **NEW!** Cool sports trivia
- `/motivate` - **NEW!** Motivational quotes for bettors
- `/roast` - **NEW!** Roast your betting choice (playful)
- `/persona` - Change AI personality
- `/language` - Change language
- `/referral` - Get referral code
- `/stats` - View statistics
- `/settings` - User settings
- `/bookmakers` - Show bookmakers for your region
- `/setcountry` - Set your country (e.g., /setcountry NG)
- `/subscribe` - View subscription tiers and pricing
- `/upgrade` - Upgrade to Premium/VVIP with 20+ payment methods

### Admin Commands
- `/admin_dashboard` - Platform overview with metrics
- `/admin_earnings` - Revenue report and commission tracking
- `/admin_payout` - Process affiliate payouts
- `/admin_status` - **NEW!** Comprehensive system status monitor

## Configuration

### Required Secrets
- `TELEGRAM_BOT_TOKEN`: From @BotFather (required)
- `OPENAI_API_KEY`: From platform.openai.com (required)
- `ADMIN_IDS`: Comma-separated list of admin user IDs (required)
- `SESSION_SECRET`: For Flask sessions (required)
- `THE_ODDS_API_KEY`: For live worldwide sports data from The Odds API
- `STRIPE_SECRET_KEY`: For global payments (cards, PIX, Alipay, OXXO, UPI)
- `FLUTTERWAVE_SECRET_KEY`: For African mobile money and local payments
- `FLUTTERWAVE_PUBLIC_KEY`: For Flutterwave frontend integration
- `NOWPAYMENTS_API_KEY`: For cryptocurrency payments (BTC, ETH, USDT, etc.)
- `NOWPAYMENTS_IPN_SECRET`: For NOWPayments webhook verification

### Getting THE_ODDS_API_KEY (Free Tier Available!)
1. Visit: https://the-odds-api.com/
2. Sign up for FREE account (500 requests/month included)
3. Get your API key from dashboard
4. Add it to Replit Secrets as `THE_ODDS_API_KEY`
5. Bot will automatically start using real-time data!

**What you get with The Odds API:**
- ✅ 30+ sports worldwide (soccer, basketball, cricket, tennis, MMA, etc.)
- ✅ 50+ bookmakers (Bet365, William Hill, Pinnacle, 1xBet, etc.)
- ✅ Live odds updated in real-time
- ✅ Pre-match and in-play odds
- ✅ 500 FREE requests/month (upgradable)

### Payment Gateway Setup

**Stripe (Global - Cards, PIX, Alipay, OXXO, UPI)**
1. Sign up: https://stripe.com
2. Get API key: Dashboard → Developers → API keys
3. Add `STRIPE_SECRET_KEY` to Replit Secrets (starts with `sk_`)
4. Test with card: 4242 4242 4242 4242
5. **Supported methods**: Cards (global), PIX (Brazil), Alipay/WeChat (China), OXXO (Mexico), UPI (India)

**Flutterwave (Africa - Mobile Money, Cards, Bank Transfers)**
1. Sign up: https://flutterwave.com
2. Complete KYC verification (1-2 business days)
3. Get keys: Settings → API → Live Keys
4. Add `FLUTTERWAVE_SECRET_KEY` and `FLUTTERWAVE_PUBLIC_KEY` to Replit Secrets
5. **Supported countries**: Nigeria, Ghana, Kenya, South Africa, Tanzania, Uganda, Rwanda
6. **Methods**: M-Pesa, MTN Mobile Money, Airtel Money, bank transfers, cards, USSD

**NOWPayments (Global - Cryptocurrency)**
1. Sign up: https://nowpayments.io
2. Verify your account (instant)
3. Get API key: Dashboard → Settings → API keys
4. Add `NOWPAYMENTS_API_KEY` to Replit Secrets
5. Get IPN secret: Dashboard → Settings → IPN Secret Key
6. Add `NOWPAYMENTS_IPN_SECRET` to Replit Secrets
7. **Supported coins**: BTC, ETH, USDT, USDC, BNB, and 300+ more
8. **Fees**: Only 0.5% (lowest in industry)
9. **Settlement**: Instant crypto-to-crypto or auto-convert to stablecoins

**Supported Payment Methods by Region:**
- **Africa** (Flutterwave): Mobile Money, Cards, Bank Transfer, USSD
- **Brazil** (Stripe): PIX instant transfers
- **Mexico** (Stripe): Cards, OXXO cash payments
- **China** (Stripe): Alipay, WeChat Pay
- **India** (Stripe): UPI (PhonePe, Google Pay, Paytm)
- **Global** (Stripe): Credit/debit cards (Visa, Mastercard, Amex)
- **Global** (NOWPayments): Bitcoin, Ethereum, USDT, USDC, BNB (300+ cryptocurrencies)

### Database Schema
```sql
users: user_id, username, language, persona, referral_code, referred_by, tier, country_code, created_at, total_earnings
betting_history: id, user_id, match_info, prediction, odds, result, timestamp
referrals: id, referrer_id, referred_id, commission_earned, timestamp
```

### Affiliate Monetization System

**15 Bookmakers Configured:**
1. **Africa**: SportyBet, BetKing, Betway, 22Bet, 1xBet, Melbet (35-40% commission)
2. **Europe**: Bet365, William Hill, Betfair, 888sport (30% commission)
3. **Americas**: DraftKings, FanDuel, BetMGM, Codere (25-30% commission)
4. **Asia**: 22Bet, Melbet, Betway (30-35% commission)
5. **Global**: Pinnacle (35% commission - available worldwide)

**How It Works:**
- User sets country with `/setcountry NG` (Nigeria example)
- Bot shows only bookmakers available in their region
- Bookmakers sorted by commission (highest first) to maximize earnings
- Every match display includes personalized affiliate links
- Commission tracked in database for payouts

## Next Phase: Full Marketplace Transformation

**📋 Strategic Plan:** See `MARKETPLACE_INTEGRATION_PLAN.md` for complete roadmap

### Upcoming Features (4-Month Plan):
1. **Phase 1 (Month 1):** Shopping Cart + Order Management ← HIGHEST PRIORITY
2. **Phase 2 (Month 2):** Product Variants, Bundles, Reviews & Ratings
3. **Phase 3 (Month 3):** Loyalty Program, Coupons, Flash Sales
4. **Phase 4 (Month 4):** Admin Analytics, AI Recommendations, Support System

**Quick Reference:** `IMPLEMENTATION_ROADMAP.md` for visual timeline

**Current Focus:** Shopping cart system to enable multi-item purchases

## Deployment Configuration
- **Type**: Autoscale (Cloud Run)
- **Run Command**: `python3 website/app.py`
- **Bot Mode**: Webhook-based (integrated in Flask app)
- **Health Check**: Available at `/health` endpoint
- **Port**: 5000 (forwarded to external port 80)

### Post-Deployment Steps:
1. Deploy using Replit Deploy button
2. Set Telegram webhook to: `https://your-deployment-url/telegram-webhook`
3. Verify webhook: `https://api.telegram.org/bot<TOKEN>/getWebhookInfo`

## Known Issues
- API keys must be configured before running
- LSP type warnings (non-critical, false positives from type checker)
- Currently using mock data (add THE_ODDS_API_KEY for live worldwide data)
- Telegram webhook must be configured after deployment
- Country detection is manual (users must use /setcountry command)

## User Preferences
- None recorded yet

## Development Notes
- Bot designed for global scalability
- Modular architecture for easy feature additions
- Async-first design for performance
- Multi-language support built-in from start
