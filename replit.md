# BETRIX Bot - Project Documentation

## Overview
BETRIX is an AI-powered sports betting Telegram bot with multi-language support, AI personas, and affiliate tracking. Built with Python, OpenAI, and python-telegram-bot.

## Project Status
**Current Phase**: MVP Development Complete
**Last Updated**: October 14, 2025

## Recent Changes
- **2025-10-14**: Complete MVP with Admin Features
  - Core bot structure with command handlers
  - OpenAI integration for AI personas (Casual, Expert, Meme)
  - SQLite database for users and affiliate tracking
  - Multi-language support (EN, ES, PT, FR)
  - Sports data service with mock betting odds
  - Referral system with commission tracking
  - **Admin control panel** with dashboard, earnings, and payout commands
  - **Database-driven admin features** (no mock data)
  - **Payout tracking system** with transaction persistence
  - **Robust admin authentication** with ID and username support

## Architecture

### Core Components
1. **Bot Layer** (`src/bot.py`): Telegram command handlers and user interaction
2. **AI Service** (`src/ai_service.py`): OpenAI integration with persona system
3. **Sports Service** (`src/sports_service.py`): Mock betting data and odds generation
4. **Database** (`src/database.py`): User management and statistics
5. **Translations** (`src/translations.py`): Multi-language support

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

## Features Implemented

### MVP Features ✅
1. Telegram bot with command handlers
2. AI-powered chat with 3 personas (Casual, Expert, Meme)
3. Real-time sports data (mock)
4. Multi-language (EN, ES, PT, FR)
5. Affiliate referral system
6. User statistics tracking
7. Interactive betting tips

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

### Database Schema
```sql
users: user_id, username, language, persona, referral_code, referred_by, tier, created_at, total_earnings
betting_history: id, user_id, match_info, prediction, odds, result, timestamp
referrals: id, referrer_id, referred_id, commission_earned, timestamp
```

## Next Phase (Planned)
1. Live betting API integration
2. Blockchain transparency
3. VVIP subscription tiers
4. Influencer analytics portal
5. Self-healing error detection
6. Advanced ML predictions
7. Payment gateway

## Known Issues
- API keys must be configured before running
- LSP type warnings (non-critical, false positives from type checker)
- Currently using mock sports data (needs real API integration)

## User Preferences
- None recorded yet

## Development Notes
- Bot designed for global scalability
- Modular architecture for easy feature additions
- Async-first design for performance
- Multi-language support built-in from start
