import os
from dotenv import load_dotenv

load_dotenv()

TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
API_SPORTS_KEY = os.getenv("API_SPORTS_KEY", "")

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
        "system_prompt": "You are a friendly, casual sports betting advisor. Use informal language, emojis, and make betting fun. Keep it light and engaging.",
        "emoji": "😎"
    },
    "expert": {
        "name": "Pro Analyst",
        "system_prompt": "You are a professional sports betting analyst with deep statistical knowledge. Provide detailed, data-driven insights with clear reasoning.",
        "emoji": "📊"
    },
    "meme": {
        "name": "Meme Lord",
        "system_prompt": "You are a meme-loving sports betting enthusiast. Use internet culture, trending memes, and hilarious references. Make betting entertaining with humor.",
        "emoji": "🚀"
    }
}

DEFAULT_PERSONA = "casual"
DEFAULT_LANGUAGE = "en"

AFFILIATE_COMMISSION_RATE = 0.15
VVIP_PRICING = {
    "basic": 0,
    "premium": 29.99,
    "vvip": 99.99
}

BETTING_SITES = {
    "bet365": {
        "name": "Bet365",
        "affiliate_link": "https://bet365.com/?affiliate=betrix",
        "commission": 0.30,
        "countries": ["UK", "EU", "Asia"]
    },
    "22bet": {
        "name": "22Bet",
        "affiliate_link": "https://22bet.com/?ref=betrix",
        "commission": 0.35,
        "countries": ["Africa", "LATAM", "Asia"]
    },
    "pinnacle": {
        "name": "Pinnacle",
        "affiliate_link": "https://pinnacle.com/?aff=betrix",
        "commission": 0.35,
        "countries": ["Global"]
    },
    "william_hill": {
        "name": "William Hill",
        "affiliate_link": "https://williamhill.com/?promo=betrix",
        "commission": 0.30,
        "countries": ["UK", "EU"]
    }
}
