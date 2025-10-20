import random
import requests
from datetime import datetime, timedelta
from typing import List, Dict, Optional
from src.config import API_SPORTS_KEY, BETTING_SITES

class SportsDataService:
    def __init__(self):
        self.api_key = API_SPORTS_KEY
        self.base_url = "https://api.the-odds-api.com/v4"
        self.use_live_data = bool(self.api_key)
        
        # Sports supported by The Odds API
        self.sports = [
            'soccer_epl', 'soccer_spain_la_liga', 'soccer_italy_serie_a', 'soccer_germany_bundesliga',
            'soccer_uefa_champs_league', 'americanfootball_nfl', 'basketball_nba', 'baseball_mlb',
            'icehockey_nhl', 'mma_mixed_martial_arts', 'tennis_atp', 'cricket_ipl'
        ]
        
        self.teams = {
            "premier_league": ["Man City", "Arsenal", "Liverpool", "Chelsea", "Man Utd", "Tottenham"],
            "la_liga": ["Real Madrid", "Barcelona", "Atletico", "Sevilla", "Valencia"],
            "serie_a": ["Inter", "AC Milan", "Juventus", "Napoli", "Roma"],
            "bundesliga": ["Bayern Munich", "Dortmund", "Leipzig", "Leverkusen"]
        }
        
        if self.use_live_data:
            print("✅ The Odds API integration enabled (Real-time betting data)")
        else:
            print("⚠️  Using mock data (API_SPORTS_KEY not set)")
    
    def _make_api_request(self, endpoint: str, params: Dict = None) -> Optional[Dict]:
        if not self.use_live_data:
            return None
        
        try:
            request_params = params or {}
            request_params['apiKey'] = self.api_key
            request_params['regions'] = 'us,uk,eu'
            request_params['oddsFormat'] = 'decimal'
            
            response = requests.get(
                f"{self.base_url}/{endpoint}",
                params=request_params,
                timeout=10
            )
            response.raise_for_status()
            return response.json()
        except Exception as e:
            print(f"API request failed: {e}")
            return None
    
    def get_live_matches(self) -> List[Dict]:
        if self.use_live_data:
            # Get in-play events from multiple sports
            live_matches = []
            for sport in self.sports[:3]:  # Check top 3 sports
                data = self._make_api_request(f"sports/{sport}/odds", {"markets": "h2h"})
                if data and isinstance(data, list):
                    for game in data[:2]:  # Get 2 from each sport
                        if self._is_game_live(game):
                            live_matches.append(self._format_odds_game(game, is_live=True))
            
            if live_matches:
                return live_matches[:3]
        
        return self._get_mock_live_matches()
    
    def _is_game_live(self, game: Dict) -> bool:
        commence_time = datetime.fromisoformat(game["commence_time"].replace("Z", "+00:00"))
        now = datetime.now(commence_time.tzinfo)
        time_diff = (now - commence_time).total_seconds() / 3600
        return 0 <= time_diff <= 3  # Game started within last 3 hours
    
    def _format_odds_game(self, game: Dict, is_live: bool = False) -> Dict:
        bookmakers = game.get("bookmakers", [])
        odds = {"home": 2.0, "draw": 3.0, "away": 2.5}
        
        if bookmakers and len(bookmakers) > 0:
            markets = bookmakers[0].get("markets", [])
            if markets and len(markets) > 0:
                outcomes = markets[0].get("outcomes", [])
                for outcome in outcomes:
                    if outcome["name"] == game["home_team"]:
                        odds["home"] = round(outcome["price"], 2)
                    elif outcome["name"] == game["away_team"]:
                        odds["away"] = round(outcome["price"], 2)
                    elif "draw" in outcome["name"].lower():
                        odds["draw"] = round(outcome["price"], 2)
        
        match = {
            "id": game["id"],
            "league": game.get("sport_title", "Unknown"),
            "home_team": game["home_team"],
            "away_team": game["away_team"],
            "odds": odds
        }
        
        if is_live:
            match["home_score"] = random.randint(0, 3)
            match["away_score"] = random.randint(0, 3)
            match["status"] = "Live"
        else:
            kickoff = datetime.fromisoformat(game["commence_time"].replace("Z", "+00:00"))
            match["kickoff"] = kickoff.strftime("%Y-%m-%d %H:%M")
        
        return match
    
    
    def get_upcoming_matches(self) -> List[Dict]:
        if self.use_live_data:
            upcoming_matches = []
            for sport in self.sports[:4]:  # Check top 4 sports
                data = self._make_api_request(f"sports/{sport}/odds", {"markets": "h2h,spreads,totals"})
                if data and isinstance(data, list):
                    for game in data[:2]:
                        commence_time = datetime.fromisoformat(game["commence_time"].replace("Z", "+00:00"))
                        if commence_time > datetime.now(commence_time.tzinfo):
                            upcoming_matches.append(self._format_odds_game(game, is_live=False))
            
            if upcoming_matches:
                return sorted(upcoming_matches, key=lambda x: x["kickoff"])[:5]
        
        return self._get_mock_upcoming_matches()
    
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
