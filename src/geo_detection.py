"""
Automatic geo-detection using IP address for user country identification
"""

import requests
from typing import Optional

class GeoDetection:
    """Detect user country from IP address"""
    
    @staticmethod
    def get_country_from_ip(ip_address: str) -> Optional[str]:
        """
        Get country code from IP address using free IP geolocation API
        
        Returns 2-letter country code (e.g., 'US', 'NG', 'GB')
        """
        if not ip_address or ip_address == '127.0.0.1':
            return None
        
        try:
            # Using ip-api.com (free tier: 45 requests/minute)
            response = requests.get(
                f"http://ip-api.com/json/{ip_address}?fields=countryCode",
                timeout=3
            )
            
            if response.status_code == 200:
                data = response.json()
                return data.get('countryCode')
        except Exception as e:
            print(f"⚠️ Geo-detection failed: {e}")
        
        return None
    
    @staticmethod
    def get_country_name(country_code: str) -> str:
        """Get full country name from code"""
        countries = {
            # Africa
            "NG": "Nigeria",
            "KE": "Kenya",
            "GH": "Ghana",
            "ZA": "South Africa",
            "TZ": "Tanzania",
            "UG": "Uganda",
            "ZM": "Zambia",
            "MW": "Malawi",
            "ET": "Ethiopia",
            "EG": "Egypt",
            "CM": "Cameroon",
            "SN": "Senegal",
            
            # Europe
            "GB": "United Kingdom",
            "IE": "Ireland",
            "DE": "Germany",
            "ES": "Spain",
            "IT": "Italy",
            "FR": "France",
            "PT": "Portugal",
            "AT": "Austria",
            "SE": "Sweden",
            "NO": "Norway",
            "DK": "Denmark",
            "RO": "Romania",
            "BG": "Bulgaria",
            "GR": "Greece",
            
            # Americas
            "US": "United States",
            "MX": "Mexico",
            "BR": "Brazil",
            "CL": "Chile",
            "AR": "Argentina",
            "CO": "Colombia",
            "PE": "Peru",
            "PA": "Panama",
            
            # Asia
            "CN": "China",
            "IN": "India",
            "JP": "Japan",
            "KR": "South Korea",
            "TH": "Thailand",
            "VN": "Vietnam",
            "ID": "Indonesia",
            "MY": "Malaysia",
            "SG": "Singapore",
            "PH": "Philippines",
            "KH": "Cambodia",
            "BD": "Bangladesh",
            "PK": "Pakistan",
            "NP": "Nepal",
            "LK": "Sri Lanka",
            
            # Middle East
            "AE": "United Arab Emirates",
            "SA": "Saudi Arabia",
            "QA": "Qatar",
            "KW": "Kuwait",
            "BH": "Bahrain",
            "OM": "Oman",
            "JO": "Jordan",
            "LB": "Lebanon",
            "TN": "Tunisia",
            "MA": "Morocco",
            "DZ": "Algeria",
            
            # Oceania
            "AU": "Australia",
            "NZ": "New Zealand",
        }
        
        return countries.get(country_code, country_code)
