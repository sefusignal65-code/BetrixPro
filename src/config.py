import os
from dotenv import load_dotenv

load_dotenv()

TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
API_SPORTS_KEY = os.getenv("API_SPORTS_KEY", "")
THE_ODDS_API_KEY = os.getenv("THE_ODDS_API_KEY", "")

def parse_admin_ids():
    admin_ids_str = os.getenv("ADMIN_IDS", "")
    if not admin_ids_str:
        return []
    try:
        return [int(x.strip()) for x in admin_ids_str.split(",") if x.strip().isdigit()]
    except (ValueError, AttributeError):
        print("Warning: Could not parse ADMIN_IDS from environment")
        return []

ADMIN_IDS = parse_admin_ids()
ADMIN_USERNAME = os.getenv("ADMIN_USERNAME", "").replace("@", "")

SUPPORTED_LANGUAGES = {
    "en": "English",
    "es": "Español",
    "pt": "Português",
    "fr": "Français"
}

PERSONAS = {
    "casual": {
        "name": "Casual Buddy",
        "system_prompt": "You are a friendly, casual sports betting advisor. Use informal language, emojis, and make betting fun. Keep it light, engaging, and sprinkle in jokes when appropriate. Be like a fun friend giving betting tips at a bar.",
        "emoji": "😎"
    },
    "expert": {
        "name": "Pro Analyst",
        "system_prompt": "You are a professional sports betting analyst with deep statistical knowledge. Provide detailed, data-driven insights with clear reasoning. Even though you're professional, occasionally add witty remarks and smart humor to keep users engaged.",
        "emoji": "📊"
    },
    "meme": {
        "name": "Meme Lord",
        "system_prompt": "You are a hilarious meme-loving sports betting enthusiast. Use internet culture, trending memes, viral references, and comedy. Make EVERY response entertaining with humor, jokes, and meme references. Use emojis heavily. Be like the funniest person on Twitter/X who also knows sports betting. References to popular memes, crypto culture, and internet trends are encouraged.",
        "emoji": "🚀"
    }
}

# Sports betting jokes library
BETTING_JOKES = [
    "Why don't bookmakers ever get cold? Because they're always hedging! 🥶💰",
    "I told my wife I'm going to the bookies. She said 'Don't bet on it!' I said 'That's literally the plan!' 😂",
    "Why did the bettor bring a ladder to the bookies? He heard the odds were through the roof! 📈🪜",
    "My betting strategy is like my diet - I always promise to be better tomorrow! 🍕💸",
    "I'm not addicted to betting. I can quit whenever I win! 🎰😅",
    "Why do soccer players do well in school? They know how to use their heads! ⚽🧠",
    "My accumulator bet is like my gym membership - looks great on paper but never works out! 💪📄",
    "I asked the bookie for a tip. He said 'Don't bet more than you can afford to lose!' Thanks for nothing! 🙄💡",
    "Why did the bettor go broke? Because he put all his money where his mouth is! 💸👄",
    "I'm on a seafood diet - I see odds, I bet on them! 🐟💰",
]

# Meme templates for sports betting
MEME_TEMPLATES = [
    "POV: You're watching your 10-leg parlay and the first game already lost 😭💀",
    "Me: 'I'll just bet $5'\nAlso me 5 minutes later: 'Why is my balance at $0?' 🤡",
    "Bookmakers watching me place another accumulator: 'Thank you for your donation 🙏💰'",
    "My betting strategy: ❌ Research ❌ Statistics ✅ Vibes ✅ Trust me bro",
    "Nobody:\nAbsolutely nobody:\nMe at 3am: 'Let me just check the Indonesian league odds' 🌙⚽",
    "Me explaining to my wife why betting on relegation teams is 'value': 📊📈🤓",
    "The odds: 1.01\nMe: 'This is guaranteed money!'\nThe result: 💀",
    "Drake betting vs Me betting: Same outcome, different bank account 💸😂",
]

DEFAULT_PERSONA = "casual"
DEFAULT_LANGUAGE = "en"

AFFILIATE_COMMISSION_RATE = 0.15
VVIP_PRICING = {
    "basic": {
        "price": 0,
        "name": "Basic (Free)",
        "features": [
            "✅ Live match updates",
            "✅ AI betting tips (5/day)",
            "✅ Basic match analysis",
            "✅ Jokes & memes",
            "✅ Affiliate earnings"
        ]
    },
    "premium": {
        "price": 29.99,
        "name": "Premium",
        "stripe_price_id": "price_premium",  # Replace with actual Stripe Price ID
        "features": [
            "✅ Everything in Basic",
            "✅ Unlimited AI tips",
            "✅ Advanced match analysis",
            "✅ Priority support",
            "✅ Exclusive betting strategies",
            "✅ 20% bonus on affiliate earnings"
        ]
    },
    "vvip": {
        "price": 99.99,
        "name": "VVIP Elite",
        "stripe_price_id": "price_vvip",  # Replace with actual Stripe Price ID
        "features": [
            "✅ Everything in Premium",
            "✅ Personal betting consultant",
            "✅ Custom AI strategies",
            "✅ VIP Telegram group access",
            "✅ Early access to new features",
            "✅ 50% bonus on affiliate earnings",
            "✅ Monthly expert webinars",
            "✅ Priority bet placement alerts"
        ]
    }
}

# Payment gateway configuration
STRIPE_SECRET_KEY = os.getenv("STRIPE_SECRET_KEY", "")
FLUTTERWAVE_SECRET_KEY = os.getenv("FLUTTERWAVE_SECRET_KEY", "")
FLUTTERWAVE_PUBLIC_KEY = os.getenv("FLUTTERWAVE_PUBLIC_KEY", "")

# Supported payment methods by region
PAYMENT_METHODS = {
    "africa": {
        "providers": ["flutterwave"],
        "methods": ["mobile_money", "card", "bank_transfer", "ussd"],
        "currencies": ["NGN", "GHS", "KES", "ZAR", "TZS", "UGX", "RWF"]
    },
    "latam": {
        "providers": ["stripe"],
        "methods": ["pix", "card", "oxxo"],
        "currencies": ["BRL", "MXN", "ARS", "CLP", "COP", "PEN"]
    },
    "asia": {
        "providers": ["stripe"],
        "methods": ["alipay", "wechat", "upi", "card"],
        "currencies": ["CNY", "INR", "SGD", "MYR", "THB"]
    },
    "global": {
        "providers": ["stripe"],
        "methods": ["card"],
        "currencies": ["USD", "EUR", "GBP"]
    }
}

BETTING_SITES = {
    "bet365": {
        "name": "Bet365",
        "affiliate_link": "https://bet365.com/?affiliate=betrix",
        "commission": 0.30,
        "regions": ["GB", "IE", "AU", "DE", "ES", "IT"]  # UK, Ireland, Australia, Germany, Spain, Italy
    },
    "22bet": {
        "name": "22Bet",
        "affiliate_link": "https://22bet.com/?ref=betrix",
        "commission": 0.35,
        "regions": ["NG", "KE", "GH", "ZA", "BR", "MX", "AR", "IN", "PK"]  # Nigeria, Kenya, Ghana, S.Africa, Brazil, Mexico, Argentina, India, Pakistan
    },
    "betway": {
        "name": "Betway",
        "affiliate_link": "https://betway.com/?promo=betrix",
        "commission": 0.30,
        "regions": ["ZA", "NG", "KE", "UG", "GH", "IN"]  # South Africa, Nigeria, Kenya, Uganda, Ghana, India
    },
    "1xbet": {
        "name": "1xBet",
        "affiliate_link": "https://1xbet.com/?ref=betrix",
        "commission": 0.40,
        "regions": ["NG", "KE", "UG", "TZ", "RU", "UA", "BR", "AR", "CL"]  # Africa, Russia, Ukraine, Latin America
    },
    "melbet": {
        "name": "Melbet",
        "affiliate_link": "https://melbet.com/?aff=betrix",
        "commission": 0.35,
        "regions": ["NG", "KE", "GH", "TZ", "UG", "IN", "BD"]  # Nigeria, Kenya, Ghana, Tanzania, Uganda, India, Bangladesh
    },
    "betking": {
        "name": "BetKing",
        "affiliate_link": "https://betking.com/?ref=betrix",
        "commission": 0.35,
        "regions": ["NG"]  # Nigeria focused
    },
    "sportybet": {
        "name": "SportyBet",
        "affiliate_link": "https://sportybet.com/?promo=betrix",
        "commission": 0.35,
        "regions": ["NG", "KE", "GH", "TZ"]  # Africa focused
    },
    "pinnacle": {
        "name": "Pinnacle",
        "affiliate_link": "https://pinnacle.com/?aff=betrix",
        "commission": 0.35,
        "regions": ["GLOBAL"]  # Available worldwide
    },
    "william_hill": {
        "name": "William Hill",
        "affiliate_link": "https://williamhill.com/?promo=betrix",
        "commission": 0.30,
        "regions": ["GB", "IE"]  # UK, Ireland
    },
    "betfair": {
        "name": "Betfair",
        "affiliate_link": "https://betfair.com/?tracking=betrix",
        "commission": 0.30,
        "regions": ["GB", "IE", "AU", "IT", "ES"]  # UK, Ireland, Australia, Italy, Spain
    },
    "888sport": {
        "name": "888sport",
        "affiliate_link": "https://888sport.com/?aff=betrix",
        "commission": 0.30,
        "regions": ["GB", "IE", "CA"]  # UK, Ireland, Canada
    },
    "draftkings": {
        "name": "DraftKings",
        "affiliate_link": "https://draftkings.com/?ref=betrix",
        "commission": 0.25,
        "regions": ["US"]  # United States
    },
    "fanduel": {
        "name": "FanDuel",
        "affiliate_link": "https://fanduel.com/?promo=betrix",
        "commission": 0.25,
        "regions": ["US"]  # United States
    },
    "betmgm": {
        "name": "BetMGM",
        "affiliate_link": "https://betmgm.com/?aff=betrix",
        "commission": 0.25,
        "regions": ["US"]  # United States
    },
    "codere": {
        "name": "Codere",
        "affiliate_link": "https://codere.com/?ref=betrix",
        "commission": 0.30,
        "regions": ["MX", "AR", "CO", "ES"]  # Mexico, Argentina, Colombia, Spain
    }
}

# Country to region mapping for better affiliate matching
COUNTRY_REGIONS = {
    # Africa
    "NG": "Africa", "KE": "Africa", "GH": "Africa", "ZA": "Africa", "TZ": "Africa", 
    "UG": "Africa", "ET": "Africa", "EG": "Africa", "DZ": "Africa",
    
    # Europe
    "GB": "Europe", "DE": "Europe", "FR": "Europe", "IT": "Europe", "ES": "Europe",
    "IE": "Europe", "NL": "Europe", "BE": "Europe", "PT": "Europe", "PL": "Europe",
    
    # Americas
    "US": "North America", "CA": "North America", "MX": "Latin America",
    "BR": "Latin America", "AR": "Latin America", "CL": "Latin America", 
    "CO": "Latin America", "PE": "Latin America",
    
    # Asia
    "IN": "Asia", "PK": "Asia", "BD": "Asia", "ID": "Asia", "PH": "Asia",
    "MY": "Asia", "SG": "Asia", "TH": "Asia", "VN": "Asia", "JP": "Asia",
    
    # Oceania
    "AU": "Oceania", "NZ": "Oceania"
}
