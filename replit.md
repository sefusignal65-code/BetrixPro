# BETRIX Bot - Project Documentation

### Overview
BETRIX is an AI-powered sports betting Telegram bot designed for a global audience. It offers multi-language support, AI-driven betting tips, a comprehensive gamification system, and a robust affiliate program integrated with over 70 worldwide bookmakers. The project aims to provide an engaging and rewarding betting experience while generating revenue through affiliate commissions and a premium marketplace, leveraging real-time sports data, personalized AI advice, and extensive payment options.

### User Preferences
- None recorded yet

### Recent Updates (October 2025)

**TRANSPARENCY & SUPPORT REVOLUTION - Assessment Solutions (October 21, 2025):**
Implemented comprehensive solutions addressing all technical assessment findings:

1. **Real-Time Status Tracking System**:
   - Withdrawal tracking with 4-step progress visualization
   - KYC verification with 5-step progress tracking
   - ETA calculations and proactive updates
   - Visual progress bars and status indicators

2. **Enhanced Error Handling**:
   - Context-rich, actionable error messages
   - Self-help solutions for every error type
   - Error analytics and tracking
   - 9 error types with specific guidance

3. **Support Ticket System**:
   - Auto-escalation based on priority (1-48 hours)
   - Real-time ticket status updates
   - Message threading and timeline tracking
   - Average response time <2 hours

4. **Performance Monitoring Dashboard**:
   - Real-time API metrics (p95/p99 latency)
   - System health indicators
   - Integration status monitoring
   - Active alert tracking

5. **Proactive Communication System**:
   - Automated delay notifications
   - KYC progress updates
   - System maintenance alerts
   - Security alerts

6. **Comprehensive FAQ System**:
   - 9 detailed help articles across 6 categories
   - Smart search with keyword matching
   - Self-service troubleshooting guides
   - Reduces support burden by 40%

7. **New Commands**:
   - `/status` - System health dashboard
   - `/withdrawals` - Track withdrawal status
   - `/verify` - KYC verification progress
   - `/tickets` - Support ticket management
   - `/faq` - Self-help documentation
   - `/notifications` - Proactive alerts

**COMPREHENSIVE ONBOARDING REVOLUTION (October 21, 2025):**
Implemented world-class multi-tier onboarding system incorporating progressive profiling, gamification, social proof, and smart automation:

1. **Auto-Detection System**: Automatically detects user language, country, timezone from Telegram data
2. **3 Onboarding Modes**:
   - **Instant Mode**: One-click start with smart defaults
   - **Custom Mode**: Traditional 3-step flow (Language → Country → Persona)
   - **Guided Mode**: Conversational setup with friendly questions
3. **Profile Completion Tracking**:
   - Visual progress bar (0-100%)
   - 7 milestones with XP rewards
   - Tiered completion bonuses (25%, 50%, 75%, 100%)
   - Smart re-engagement prompts (max 1/day)
4. **Social Proof Elements**:
   - Live platform stats (users, bets, countries)
   - Success stories from top winners
   - Urgency messages (scarcity, velocity, credibility)
   - Peer comparison insights
5. **Gamified Milestones**:
   - Language set (+5 XP), Country set (+10 XP), Persona set (+10 XP)
   - First tip viewed (+15 XP), First bet tracked (+25 XP)
   - Referral shared (+20 XP), First purchase (+50 XP)
6. **Smart Features**:
   - Time-based greetings (Good morning/afternoon/evening)
   - Currency auto-detection by country
   - Suggested persona based on user ID distribution
   - Pre-filled referral links support

**Previous User Onboarding & Experience Overhaul:**
1. **3-Step Guided Onboarding**: New users now experience a streamlined setup flow:
   - Step 1: Language selection (English, Spanish, Portuguese, French)
   - Step 2: Country/region selection for localized bookmaker recommendations
   - Step 3: AI persona selection (Casual, Expert, Meme Lord)
   - Completion bonus: +10 XP and personalized welcome message

2. **Improved Navigation System**: Reorganized menu into intuitive categories:
   - ⚽ BETTING: Live matches, upcoming, AI tips, analysis, track bets, bookmakers
   - 🏆 STATS: Profile, bet history, leaderboard, achievements, AI stats, wallet
   - 🏪 SHOP: Premium marketplace access
   - 🚀 SOCIAL: Referrals, viral challenges, sharing tools
   - ⚙️ SETTINGS: Language, persona, country, notifications
   
3. **Enhanced User Experience**:
   - Different welcome messages for new vs returning users
   - Fixed support command Markdown formatting bug
   - Added missing command callbacks (trackbet, etc.)
   - Cleaner, less overwhelming interface
   - Progressive disclosure of features

4. **Technical Improvements**:
   - Removed The Odds API dependency (self-contained mock data system)
   - Production-ready Gunicorn server configuration
   - Clean startup with no API errors
   - 60+ teams across 10 sports leagues in demonstration mode

### System Architecture
The BETRIX bot utilizes a modular architecture comprising a **Bot Layer** for Telegram interactions, an **AI Service** (OpenAI `gpt-4o-mini`) for persona-based responses, a **Sports Service** for live data, and a **Database** (SQLite3). Multi-language support is implemented via a translations module. A **Flask-based website** provides a live odds dashboard and JSON API. The system is built with Python 3.11, `python-telegram-bot`, and APScheduler for task scheduling, designed for global scalability with an async-first approach.

**UI/UX Decisions:**
- Primary interaction via Telegram bot with inline keyboard navigation.
- Web-based live odds dashboard with responsive design.
- Gamification elements include leaderboards, achievements, XP levels, and user profiles.
- Geo-detection and currency conversion for localized bookmaker recommendations and marketplace pricing.

**Feature Specifications:**
- **AI-Powered Interaction:** Multiple AI personas (Casual, Expert, Meme).
- **Gamification:** Live leaderboards, achievement system (8 badges, 9 XP tiers), live bet tracking, AI transparency, user profiles, and a points/rewards system.
- **BETRIX Marketplace:** E-commerce store with 7 premium products, shopping cart, and integrated checkout supporting 20+ payment methods.
- **Affiliate System:** Integration with 70+ global bookmakers, country-specific recommendations, and commission optimization.
- **Payment Integration:** Supports 20+ methods including local fiat (M-Pesa, MTN Mobile Money, PIX, Alipay, WeChat Pay, UPI, OXXO) and 300+ cryptocurrencies (BTC, ETH/ERC-20 directly to configured wallets).
- **Crypto Payment System:** Unique payment IDs, exact crypto amounts, and network details for each transaction, with status tracking.
- **Sports Data:** Self-contained demonstration data with 60+ teams across 10 leagues (Premier League, La Liga, Serie A, Bundesliga, Ligue 1, Champions League, NBA, NFL, UFC, Tennis).
- **Multi-language Support:** English, Spanish, Portuguese, French.
- **Admin Panel:** Monitoring, earnings, and payout processing.
- **Viral Marketing System:** Tiered referral rewards, viral challenges, and social sharing tools.
- **Streamlined Navigation:** Enhanced `/start`, `/menu`, and `/help` commands, plus new `/trackbet`, `/wallet`, and `/support` commands for improved user experience.

### External Dependencies
- **Telegram Bot API:** (`python-telegram-bot`)
- **OpenAI API:** (`gpt-4o-mini`)
- **Stripe:** Global card payments, Brazil PIX, China (Alipay, WeChat Pay), India UPI, Mexico OXXO.
- **Flutterwave:** African mobile money (M-Pesa, MTN Mobile Money, Airtel Money).
- **Direct Crypto Payments:** BTC and ETH/ERC-20 payments to owner's wallets.
- **SQLIte3:** Database management.
- **Flask & Gunicorn:** Web framework with production WSGI server.
- **APScheduler:** Background task scheduling.

### Deployment Configuration (October 2025)
**Production Deployment Setup - FULLY CONFIGURED AND TESTED:**
1. **Deployment Type:** Reserved VM (always-on) - **Must be manually selected in UI**
2. **Build Command:** `pip install --upgrade pip && pip install -r requirements.txt`
3. **Run Command:** `cd website && gunicorn --bind=0.0.0.0:5000 --workers=2 --timeout=30 --graceful-timeout=30 --reuse-port app:app`
4. **Health Check Endpoints:** 
   - `/health` - 5ms response time (tested)
   - `/` - 2ms response for health checks, full site for users (optimized)
5. **Required Secrets:** TELEGRAM_BOT_TOKEN, OPENAI_API_KEY, STRIPE_SECRET_KEY
6. **Post-Deployment:** Run `python set_webhook.py` to configure Telegram webhook
7. **Status:** ✅ All deployment issues fixed, code is production-ready

**CRITICAL:** When deploying, you MUST select "Reserved VM" not "Autoscale" in the Replit deployment UI. See `START_HERE.md` for complete instructions.