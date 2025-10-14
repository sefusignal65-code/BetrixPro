import random
from datetime import datetime, timedelta
from typing import List, Dict

class SportsDataService:
    def __init__(self):
        self.teams = {
            "premier_league": ["Man City", "Arsenal", "Liverpool", "Chelsea", "Man Utd", "Tottenham"],
            "la_liga": ["Real Madrid", "Barcelona", "Atletico", "Sevilla", "Valencia"],
            "serie_a": ["Inter", "AC Milan", "Juventus", "Napoli", "Roma"],
            "bundesliga": ["Bayern Munich", "Dortmund", "Leipzig", "Leverkusen"]
        }
    
    def get_live_matches(self) -> List[Dict]:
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
    
    def get_upcoming_matches(self) -> List[Dict]:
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
    
    def format_match_info(self, match: Dict) -> str:
        if "home_score" in match:
            return f"⚽ {match['league']}\n{match['home_team']} {match['home_score']} - {match['away_score']} {match['away_team']}\n📊 Status: {match['status']}"
        else:
            return f"⚽ {match['league']}\n{match['home_team']} vs {match['away_team']}\n🕐 {match['kickoff']}"
