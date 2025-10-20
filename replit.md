# BETRIX Bot - Project Documentation

## Overview
BETRIX is an AI-powered sports betting Telegram bot with multi-language support, AI personas, and affiliate tracking. Built with Python, OpenAI, and python-telegram-bot.

## Project Status
**Current Phase**: Production Ready - Bot + Website Live
**Last Updated**: October 20, 2025

## Recent Changes
- **2025-10-20**: Live Sports Data & Website Launch
  - **API-Sports integration** for real-time fixtures and odds
  - **Affiliate monetization** with Bet365, 22Bet, Pinnacle, William Hill
  - **Full website** built with Flask backend on port 5000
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

### Commands
- `/start` - Welcome and initialization
- `/help` - Command list
- `/live` - Live matches
- `/upcoming` - Upcoming games
- `/tips` - AI betting tips
- `/analyze` - Match analysis
- `/persona` - Change AI personality
- `/language` - Change language
- `/referral` - Get referral code
- `/stats` - View statistics
- `/settings` - User settings

## Configuration

### Required Secrets
- `TELEGRAM_BOT_TOKEN`: From @BotFather
- `OPENAI_API_KEY`: From platform.openai.com
- `ADMIN_IDS`: Comma-separated list of admin user IDs
- `SESSION_SECRET`: For Flask sessions
- `API_SPORTS_KEY`: (Optional) For live sports data from API-Sports

### Database Schema
```sql
users: user_id, username, language, persona, referral_code, referred_by, tier, created_at, total_earnings
betting_history: id, user_id, match_info, prediction, odds, result, timestamp
referrals: id, referrer_id, referred_id, commission_earned, timestamp
```

## Next Phase (Planned)
1. ~~Live betting API integration~~ ✅ COMPLETE
2. Blockchain transparency
3. VVIP subscription tiers
4. Influencer analytics portal
5. Self-healing error detection
6. Advanced ML predictions
7. Payment gateway
8. Production deployment optimization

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
- Currently using mock data (add API_SPORTS_KEY for live data)
- Telegram webhook must be configured after deployment
- Optional: Enable Telegram Markdown/HTML parse mode for bold affiliate text

## User Preferences
- None recorded yet

## Development Notes
- Bot designed for global scalability
- Modular architecture for easy feature additions
- Async-first design for performance
- Multi-language support built-in from start
