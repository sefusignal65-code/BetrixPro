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
