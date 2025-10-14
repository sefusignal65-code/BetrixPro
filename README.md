# BETRIX - AI-Powered Sports Betting Bot 🚀

**BETRIX** is an AI-powered sports betting and media bot designed to dominate global markets. It blends real-time betting insights, meme culture, influencer portals, and emotionally intelligent personas into one Telegram-based experience.

## 🌟 Features

### Core Capabilities
- ⚡ **Real-time Sports Data**: Live match updates with betting odds
- 🤖 **AI-Powered Analysis**: OpenAI-driven match predictions and betting tips
- 🎭 **Multiple Personas**: Choose between Casual, Expert, or Meme Lord personalities
- 🌍 **Multi-language Support**: English, Spanish, Portuguese, and French
- 💰 **Affiliate System**: Referral tracking with commission calculations
- 📊 **User Statistics**: Track your betting history and performance

### AI Personas
- **😎 Casual Buddy**: Fun, friendly, and engaging betting companion
- **📊 Pro Analyst**: Professional analysis with data-driven insights
- **🚀 Meme Lord**: Internet culture meets sports betting

### Supported Languages
- 🇬🇧 English
- 🇪🇸 Español (Spanish)
- 🇵🇹 Português (Portuguese)
- 🇫🇷 Français (French)

## 🚀 Quick Start

### Prerequisites
1. Python 3.11+
2. Telegram Bot Token (from @BotFather)
3. OpenAI API Key

### Setup

1. **Get API Keys**
   - **Telegram Bot**: 
     - Open Telegram and search for @BotFather
     - Send `/newbot` and follow instructions
     - Copy the API token
   
   - **OpenAI API**: 
     - Visit platform.openai.com
     - Create account and generate API key

2. **Configure Environment**
   - The bot will prompt you for API keys when you run it
   - Or set them in the Replit Secrets tab:
     - `TELEGRAM_BOT_TOKEN` (Required)
     - `OPENAI_API_KEY` (Required)
     - `ADMIN_IDS` (Optional - comma-separated user IDs for admin access)
     - `ADMIN_USERNAME` (Optional - Telegram username for admin access)

3. **Run the Bot**
   - Click the "Run" button in Replit
   - The bot will start automatically
   - Admin commands will only work if you've configured admin credentials

## 📱 Commands

### Core Features
- `/start` - Initialize the bot and get welcome message
- `/help` - Show all available commands
- `/live` - View live matches with current odds
- `/upcoming` - See upcoming matches and schedules
- `/tips` - Get AI-powered betting tips
- `/analyze` - Deep analysis of specific matches

### Personalization
- `/persona` - Change AI personality (casual/expert/meme)
- `/language` - Switch language preference
- `/settings` - View your current settings

### Affiliate & Stats
- `/referral` - Get your referral code and link
- `/stats` - View your betting statistics

### Admin Commands (Admin Only) 👑
- `/admin_dashboard` - View comprehensive admin dashboard
- `/admin_earnings` - Show detailed earnings report  
- `/admin_payout` - Trigger payout distribution (with confirmation)

## 🏗️ Architecture

### Project Structure
```
betrix-bot/
├── src/
│   ├── bot.py              # Main bot logic and command handlers
│   ├── ai_service.py       # OpenAI integration and persona management
│   ├── sports_service.py   # Sports data and betting odds
│   ├── admin_service.py    # Admin controls, earnings, and payouts
│   ├── database.py         # SQLite database for users and stats
│   ├── translations.py     # Multi-language support
│   └── config.py           # Configuration and settings
├── main.py                 # Entry point
├── .env.example            # Environment variables template
└── README.md              # This file
```

### Tech Stack
- **Bot Framework**: python-telegram-bot
- **AI Engine**: OpenAI GPT-4o-mini
- **Database**: SQLite3
- **Async**: asyncio + aiohttp
- **Scheduling**: APScheduler

## 💰 Affiliate System

Share your referral code with friends and earn **15% commission** on their activity!

1. Get your code: `/referral`
2. Share the link: `t.me/your_bot?start=BETRIX123456`
3. Track earnings: `/stats`

## 🎯 Roadmap

### Phase 1 (MVP) ✅
- Telegram bot interface
- AI-powered responses with personas
- Mock sports data and betting odds
- Multi-language support
- Basic affiliate tracking

### Phase 2 (Coming Soon)
- Live betting API integration
- Blockchain transaction transparency
- VVIP subscription tiers
- Influencer analytics portal
- Self-healing error detection
- Advanced ML predictions
- Payment gateway integration

## 🔒 Security

- API keys stored securely in environment variables
- SQLite database for local data storage
- No sensitive data logged

## 🤝 Contributing

BETRIX is designed to be modular and extensible. Future enhancements include:
- Integration with live betting APIs
- Blockchain-based transparency
- Advanced ML prediction models
- Self-healing error detection

## 📄 License

This project is proprietary. All rights reserved.

## 🆘 Support

For issues or questions:
1. Check the `/help` command in the bot
2. Review this README
3. Contact the development team

---

**BETRIX** - Where AI meets sports betting 🎯⚽🏀
