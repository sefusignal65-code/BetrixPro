import random
import requests
from datetime import datetime, timedelta
from typing import List, Dict, Optional
from src.config import API_SPORTS_KEY, BETTING_SITES

class SportsDataService:
    def __init__(self):
        self.api_key = API_SPORTS_KEY
        self.base_url = "https://v3.football.api-sports.io"
        self.use_live_data = bool(self.api_key)
        
        self.teams = {
            "premier_league": ["Man City", "Arsenal", "Liverpool", "Chelsea", "Man Utd", "Tottenham"],
            "la_liga": ["Real Madrid", "Barcelona", "Atletico", "Sevilla", "Valencia"],
            "serie_a": ["Inter", "AC Milan", "Juventus", "Napoli", "Roma"],
            "bundesliga": ["Bayern Munich", "Dortmund", "Leipzig", "Leverkusen"]
        }
        
        if self.use_live_data:
            print("✅ API-Sports integration enabled")
        else:
            print("⚠️  Using mock data (API_SPORTS_KEY not set)")
    
    def _make_api_request(self, endpoint: str, params: Dict = None) -> Optional[Dict]:
        if not self.use_live_data:
            return None
        
        try:
            headers = {'x-apisports-key': self.api_key}
            response = requests.get(
                f"{self.base_url}/{endpoint}",
                headers=headers,
                params=params or {},
                timeout=10
            )
            response.raise_for_status()
            return response.json()
        except Exception as e:
            print(f"API request failed: {e}")
            return None
    
    def get_live_matches(self) -> List[Dict]:
        if self.use_live_data:
            data = self._make_api_request("fixtures", {"live": "all"})
            if data and data.get("response"):
                return self._format_live_matches(data["response"][:3])
        
        return self._get_mock_live_matches()
    
    def _format_live_matches(self, fixtures: List[Dict]) -> List[Dict]:
        matches = []
        for fixture in fixtures:
            match = {
                "id": fixture["fixture"]["id"],
                "league": fixture["league"]["name"],
                "home_team": fixture["teams"]["home"]["name"],
                "away_team": fixture["teams"]["away"]["name"],
                "home_score": fixture["goals"]["home"] or 0,
                "away_score": fixture["goals"]["away"] or 0,
                "status": fixture["fixture"]["status"]["short"],
                "odds": self._get_fixture_odds(fixture["fixture"]["id"])
            }
            matches.append(match)
        return matches
    
    def _get_fixture_odds(self, fixture_id: int) -> Dict:
        if self.use_live_data:
            data = self._make_api_request("odds", {"fixture": fixture_id})
            if data and data.get("response") and len(data["response"]) > 0:
                bookmakers = data["response"][0].get("bookmakers", [])
                if bookmakers:
                    for bet in bookmakers[0].get("bets", []):
                        if bet["name"] == "Match Winner":
                            values = bet["values"]
                            return {
                                "home": float(values[0]["odd"]) if len(values) > 0 else 2.0,
                                "draw": float(values[1]["odd"]) if len(values) > 1 else 3.0,
                                "away": float(values[2]["odd"]) if len(values) > 2 else 2.5
                            }
        
        return {
            "home": round(random.uniform(1.5, 4.0), 2),
            "draw": round(random.uniform(2.5, 4.5), 2),
            "away": round(random.uniform(1.5, 4.0), 2)
        }
    
    def get_upcoming_matches(self) -> List[Dict]:
        if self.use_live_data:
            today = datetime.now().strftime("%Y-%m-%d")
            data = self._make_api_request("fixtures", {"date": today})
            if data and data.get("response"):
                upcoming = [f for f in data["response"] if f["fixture"]["status"]["short"] == "NS"]
                if upcoming:
                    return self._format_upcoming_matches(upcoming[:5])
        
        return self._get_mock_upcoming_matches()
    
    def _format_upcoming_matches(self, fixtures: List[Dict]) -> List[Dict]:
        matches = []
        for fixture in fixtures:
            kickoff_dt = datetime.fromisoformat(fixture["fixture"]["date"].replace("Z", "+00:00"))
            match = {
                "id": fixture["fixture"]["id"],
                "league": fixture["league"]["name"],
                "home_team": fixture["teams"]["home"]["name"],
                "away_team": fixture["teams"]["away"]["name"],
                "kickoff": kickoff_dt.strftime("%Y-%m-%d %H:%M"),
                "odds": self._get_fixture_odds(fixture["fixture"]["id"])
            }
            matches.append(match)
        return matches
    
    def get_betting_tips(self) -> List[Dict]:
        tips = [
            {
                "match": "Man City vs Arsenal",
                "tip": "Over 2.5 Goals",
                "odds": 1.85,
                "confidence": "High",
                "reasoning": "Both teams average 2.8 goals per game in last 5 matches"
            },
            {
                "match": "Real Madrid vs Barcelona",
                "tip": "BTTS (Both Teams to Score)",
                "odds": 1.70,
                "confidence": "Medium",
                "reasoning": "El Clasico historically sees both teams scoring"
            },
            {
                "match": "Bayern Munich vs Dortmund",
                "tip": "Home Win",
                "odds": 1.65,
                "confidence": "High",
                "reasoning": "Bayern unbeaten at home this season, 85% win rate"
            }
        ]
        return tips
    
    def get_affiliate_links(self, region: str = "Global") -> str:
        links_text = "\n\n🎯 **Place Your Bets:**\n"
        
        for site_id, site in BETTING_SITES.items():
            if region in site["countries"] or "Global" in site["countries"]:
                links_text += f"• {site['name']}: {site['affiliate_link']}\n"
        
        return links_text
    
    def format_match_info(self, match: Dict) -> str:
        if "home_score" in match:
            match_info = f"⚽ {match['league']}\n{match['home_team']} {match['home_score']} - {match['away_score']} {match['away_team']}\n📊 Status: {match['status']}"
        else:
            match_info = f"⚽ {match['league']}\n{match['home_team']} vs {match['away_team']}\n🕐 {match['kickoff']}"
        
        odds = match.get('odds', {})
        if odds:
            match_info += f"\n💰 Odds: Home {odds.get('home', 'N/A')} | Draw {odds.get('draw', 'N/A')} | Away {odds.get('away', 'N/A')}"
        
        return match_info
    
    def _get_mock_live_matches(self) -> List[Dict]:
        matches = []
        leagues = list(self.teams.keys())
        
        for i in range(3):
            league = random.choice(leagues)
            teams = random.sample(self.teams[league], 2)
            
            home_score = random.randint(0, 3)
            away_score = random.randint(0, 3)
            
            match = {
                "id": f"match_{i}",
                "league": league.replace("_", " ").title(),
                "home_team": teams[0],
                "away_team": teams[1],
                "home_score": home_score,
                "away_score": away_score,
                "status": random.choice(["Live", "HT", "45'"]),
                "odds": {
                    "home": round(random.uniform(1.5, 4.0), 2),
                    "draw": round(random.uniform(2.5, 4.5), 2),
                    "away": round(random.uniform(1.5, 4.0), 2)
                }
            }
            matches.append(match)
        
        return matches
    
    def _get_mock_upcoming_matches(self) -> List[Dict]:
        matches = []
        leagues = list(self.teams.keys())
        
        for i in range(5):
            league = random.choice(leagues)
            teams = random.sample(self.teams[league], 2)
            
            kickoff_time = datetime.now() + timedelta(hours=random.randint(1, 48))
            
            match = {
                "id": f"upcoming_{i}",
                "league": league.replace("_", " ").title(),
                "home_team": teams[0],
                "away_team": teams[1],
                "kickoff": kickoff_time.strftime("%Y-%m-%d %H:%M"),
                "odds": {
                    "home": round(random.uniform(1.5, 4.0), 2),
                    "draw": round(random.uniform(2.5, 4.5), 2),
                    "away": round(random.uniform(1.5, 4.0), 2),
                    "over_2.5": round(random.uniform(1.6, 2.2), 2),
                    "under_2.5": round(random.uniform(1.6, 2.2), 2)
                }
            }
            matches.append(match)
        
        return matches
