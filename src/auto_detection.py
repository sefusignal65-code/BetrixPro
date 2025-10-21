"""
BETRIX Auto-Detection System
Automatically detect user preferences from Telegram data
"""

from datetime import datetime
import pytz

# Language code mapping
LANGUAGE_MAPPING = {
    'en': 'en',
    'es': 'es',
    'pt': 'pt',
    'fr': 'fr',
    'ru': 'en',  # Fallback to English
    'de': 'en',
    'ar': 'en',
    'hi': 'en',
    'zh': 'en',
}

# Country detection from language code
LANGUAGE_TO_COUNTRY = {
    'en-US': 'US',
    'en-GB': 'GB',
    'en-NG': 'NG',
    'en-KE': 'KE',
    'en-ZA': 'ZA',
    'es-ES': 'ES',
    'es-MX': 'MX',
    'es-AR': 'AR',
    'es-CO': 'CO',
    'pt-BR': 'BR',
    'pt-PT': 'PT',
    'fr-FR': 'FR',
    'fr-CA': 'CA',
}

# Popular betting countries with flags
COUNTRY_DATA = {
    'NG': {'name': 'Nigeria', 'flag': '🇳🇬', 'currency': 'NGN', 'timezone': 'Africa/Lagos'},
    'GB': {'name': 'United Kingdom', 'flag': '🇬🇧', 'currency': 'GBP', 'timezone': 'Europe/London'},
    'US': {'name': 'United States', 'flag': '🇺🇸', 'currency': 'USD', 'timezone': 'America/New_York'},
    'BR': {'name': 'Brazil', 'flag': '🇧🇷', 'currency': 'BRL', 'timezone': 'America/Sao_Paulo'},
    'MX': {'name': 'Mexico', 'flag': '🇲🇽', 'currency': 'MXN', 'timezone': 'America/Mexico_City'},
    'KE': {'name': 'Kenya', 'flag': '🇰🇪', 'currency': 'KES', 'timezone': 'Africa/Nairobi'},
    'ZA': {'name': 'South Africa', 'flag': '🇿🇦', 'currency': 'ZAR', 'timezone': 'Africa/Johannesburg'},
    'GH': {'name': 'Ghana', 'flag': '🇬🇭', 'currency': 'GHS', 'timezone': 'Africa/Accra'},
    'ES': {'name': 'Spain', 'flag': '🇪🇸', 'currency': 'EUR', 'timezone': 'Europe/Madrid'},
    'AR': {'name': 'Argentina', 'flag': '🇦🇷', 'currency': 'ARS', 'timezone': 'America/Argentina/Buenos_Aires'},
    'CO': {'name': 'Colombia', 'flag': '🇨🇴', 'currency': 'COP', 'timezone': 'America/Bogota'},
    'IN': {'name': 'India', 'flag': '🇮🇳', 'currency': 'INR', 'timezone': 'Asia/Kolkata'},
    'PH': {'name': 'Philippines', 'flag': '🇵🇭', 'currency': 'PHP', 'timezone': 'Asia/Manila'},
    'AU': {'name': 'Australia', 'flag': '🇦🇺', 'currency': 'AUD', 'timezone': 'Australia/Sydney'},
    'CA': {'name': 'Canada', 'flag': '🇨🇦', 'currency': 'CAD', 'timezone': 'America/Toronto'},
}

class AutoDetectionService:
    """Automatically detect user preferences from Telegram data"""
    
    def __init__(self):
        pass
    
    def detect_language(self, telegram_user) -> str:
        """Detect language from Telegram user settings"""
        try:
            if hasattr(telegram_user, 'language_code') and telegram_user.language_code:
                lang_code = telegram_user.language_code.lower()[:2]
                return LANGUAGE_MAPPING.get(lang_code, 'en')
        except:
            pass
        return 'en'
    
    def detect_country(self, telegram_user) -> str:
        """Detect country from Telegram user language_code"""
        try:
            if hasattr(telegram_user, 'language_code') and telegram_user.language_code:
                full_code = telegram_user.language_code
                
                # Check for full locale like en-US, pt-BR
                if '-' in full_code:
                    country = LANGUAGE_TO_COUNTRY.get(full_code, None)
                    if country:
                        return country
                
                # Fallback based on language
                lang = full_code[:2].lower()
                if lang == 'pt':
                    return 'BR'  # Most Portuguese speakers are Brazilian
                elif lang == 'es':
                    return 'MX'  # Mexico has largest Spanish betting market
                elif lang == 'fr':
                    return 'FR'
                elif lang == 'en':
                    return 'NG'  # Nigeria has huge English betting market
        except:
            pass
        
        return 'NG'  # Default to Nigeria (huge betting market)
    
    def detect_timezone(self, country_code: str) -> str:
        """Get timezone for country"""
        country_data = COUNTRY_DATA.get(country_code, COUNTRY_DATA['NG'])
        return country_data['timezone']
    
    def get_local_time(self, country_code: str) -> datetime:
        """Get current local time for country"""
        tz_name = self.detect_timezone(country_code)
        try:
            tz = pytz.timezone(tz_name)
            return datetime.now(tz)
        except:
            return datetime.now()
    
    def get_country_info(self, country_code: str) -> dict:
        """Get full country information"""
        return COUNTRY_DATA.get(country_code, COUNTRY_DATA['NG'])
    
    def suggest_persona(self, user_id: int) -> str:
        """Suggest persona based on user ID (simple hash-based suggestion)"""
        # Use user ID to distribute personas evenly
        personas = ['casual', 'expert', 'meme']
        return personas[user_id % 3]
    
    def get_greeting_time(self, country_code: str) -> str:
        """Get time-appropriate greeting"""
        local_time = self.get_local_time(country_code)
        hour = local_time.hour
        
        if 5 <= hour < 12:
            return "Good morning"
        elif 12 <= hour < 17:
            return "Good afternoon"
        elif 17 <= hour < 22:
            return "Good evening"
        else:
            return "Hello"
    
    def create_smart_welcome(self, telegram_user, detected_language: str, detected_country: str) -> dict:
        """Create personalized welcome message with auto-detected info"""
        country_info = self.get_country_info(detected_country)
        greeting = self.get_greeting_time(detected_country)
        
        return {
            'greeting': greeting,
            'language': detected_language,
            'country': detected_country,
            'country_name': country_info['name'],
            'flag': country_info['flag'],
            'currency': country_info['currency'],
            'timezone': country_info['timezone'],
        }
