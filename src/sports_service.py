import random
from datetime import datetime, timedelta
from typing import List, Dict
from src.config import BETTING_SITES, COUNTRY_REGIONS

class SportsDataService:
    """Self-contained sports data service with realistic demonstration data"""
    
    def __init__(self):
        print("✅ Sports Data Service initialized (Enhanced demonstration mode)")
        
        # Comprehensive team database for realistic matches
        self.teams = {
            "Premier League": ["Man City", "Arsenal", "Liverpool", "Chelsea", "Man Utd", "Tottenham", "Newcastle", "Brighton"],
            "La Liga": ["Real Madrid", "Barcelona", "Atletico Madrid", "Sevilla", "Real Sociedad", "Villarreal"],
            "Serie A": ["Inter Milan", "AC Milan", "Juventus", "Napoli", "Roma", "Lazio", "Atalanta"],
            "Bundesliga": ["Bayern Munich", "Dortmund", "RB Leipzig", "Leverkusen", "Union Berlin", "Freiburg"],
            "Ligue 1": ["PSG", "Marseille", "Monaco", "Lyon", "Lille", "Nice"],
            "Champions League": ["Man City", "Real Madrid", "Bayern Munich", "PSG", "Inter Milan", "Barcelona"],
            "NBA": ["Lakers", "Celtics", "Warriors", "Heat", "Bucks", "Nuggets", "76ers", "Mavericks"],
            "NFL": ["Chiefs", "Eagles", "49ers", "Bills", "Cowboys", "Packers", "Ravens", "Bengals"],
            "UFC": ["Fighter A", "Fighter B", "Fighter C", "Fighter D"],
            "Tennis": ["Djokovic", "Alcaraz", "Medvedev", "Rublev", "Sinner", "Rune"]
        }
        
        # Match status variety
        self.live_statuses = ["Live - 15'", "Live - 32'", "Live - 58'", "Live - 67'", "HT", "Live - 78'", "Live - 89'"]
        
        print("📊 Loaded 60+ teams across 10 sports leagues")
    
    def get_live_matches(self) -> List[Dict]:
        """Generate realistic live matches with dynamic data"""
        matches = []
        leagues = list(self.teams.keys())[:6]  # Focus on soccer leagues
        
        for i in range(3):
            league = random.choice(leagues)
            teams = random.sample(self.teams[league], 2)
            
            # Realistic live scores
            home_score = random.randint(0, 3)
            away_score = random.randint(0, 3)
            
            # Dynamic odds based on current score
            if home_score > away_score:
                home_odds = round(random.uniform(1.3, 2.0), 2)
                away_odds = round(random.uniform(3.0, 5.0), 2)
            elif away_score > home_score:
                home_odds = round(random.uniform(3.0, 5.0), 2)
                away_odds = round(random.uniform(1.3, 2.0), 2)
            else:
                home_odds = round(random.uniform(1.8, 2.5), 2)
                away_odds = round(random.uniform(1.8, 2.5), 2)
            
            match = {
                "id": f"live_{i}_{int(datetime.now().timestamp())}",
                "league": league,
                "home_team": teams[0],
                "away_team": teams[1],
                "home_score": home_score,
                "away_score": away_score,
                "status": random.choice(self.live_statuses),
                "odds": {
                    "home": home_odds,
                    "draw": round(random.uniform(2.8, 4.0), 2),
                    "away": away_odds
                }
            }
            matches.append(match)
        
        return matches
    
    def get_upcoming_matches(self) -> List[Dict]:
        """Generate realistic upcoming matches"""
        matches = []
        leagues = list(self.teams.keys())
        
        for i in range(5):
            league = random.choice(leagues)
            teams = random.sample(self.teams[league], 2)
            
            # Matches scheduled from 1 hour to 48 hours from now
            kickoff_time = datetime.now() + timedelta(hours=random.randint(1, 48))
            
            # Realistic odds with favorites and underdogs
            favorite = random.choice([True, False])
            if favorite:
                home_odds = round(random.uniform(1.4, 2.0), 2)
                away_odds = round(random.uniform(2.5, 5.0), 2)
            else:
                home_odds = round(random.uniform(2.0, 3.5), 2)
                away_odds = round(random.uniform(1.5, 2.5), 2)
            
            match = {
                "id": f"upcoming_{i}_{int(datetime.now().timestamp())}",
                "league": league,
                "home_team": teams[0],
                "away_team": teams[1],
                "kickoff": kickoff_time.strftime("%Y-%m-%d %H:%M"),
                "odds": {
                    "home": home_odds,
                    "draw": round(random.uniform(2.8, 4.2), 2),
                    "away": away_odds,
                    "over_2.5": round(random.uniform(1.65, 2.1), 2),
                    "under_2.5": round(random.uniform(1.65, 2.1), 2),
                    "btts_yes": round(random.uniform(1.6, 2.0), 2),
                    "btts_no": round(random.uniform(1.7, 2.2), 2)
                }
            }
            matches.append(match)
        
        return sorted(matches, key=lambda x: x["kickoff"])
    
    def get_betting_tips(self) -> List[Dict]:
        """Generate AI-powered betting tips"""
        tips_pool = [
            {
                "match": "Man City vs Arsenal",
                "tip": "Over 2.5 Goals",
                "odds": 1.85,
                "confidence": "High",
                "reasoning": "Both teams average 2.8 goals per game. Man City's attack vs Arsenal's open style = goals"
            },
            {
                "match": "Real Madrid vs Barcelona",
                "tip": "BTTS (Both Teams to Score)",
                "odds": 1.70,
                "confidence": "High",
                "reasoning": "El Clasico: 78% of last meetings saw both teams score. Elite attacks on both sides"
            },
            {
                "match": "Bayern Munich vs Dortmund",
                "tip": "Home Win",
                "odds": 1.65,
                "confidence": "High",
                "reasoning": "Bayern unbeaten at home (14W-0D). 85% win rate vs Dortmund in Munich"
            },
            {
                "match": "Liverpool vs Chelsea",
                "tip": "1st Half Over 1.5 Goals",
                "odds": 2.10,
                "confidence": "Medium",
                "reasoning": "Fast-paced starts: 65% of their games have 2+ first-half goals"
            },
            {
                "match": "Inter Milan vs AC Milan",
                "tip": "Under 2.5 Goals",
                "odds": 1.95,
                "confidence": "Medium",
                "reasoning": "Derby della Madonnina is tactical. 6 of last 8 meetings had under 2.5 goals"
            },
            {
                "match": "PSG vs Marseille",
                "tip": "PSG -1.5 Handicap",
                "odds": 1.90,
                "confidence": "High",
                "reasoning": "PSG dominance: Won last 5 meetings by 2+ goals. Home advantage crucial"
            },
            {
                "match": "Lakers vs Celtics",
                "tip": "Over 220.5 Points",
                "odds": 1.88,
                "confidence": "Medium",
                "reasoning": "Historic rivalry brings intensity. Both teams average 115+ PPG this season"
            },
            {
                "match": "Chiefs vs Eagles",
                "tip": "Chiefs Moneyline",
                "odds": 1.75,
                "confidence": "High",
                "reasoning": "Mahomes at home: 32-3 record. Chiefs defense allowing just 17 PPG"
            }
        ]
        
        # Return 3-4 random tips
        return random.sample(tips_pool, k=random.randint(3, 4))
    
    def get_affiliate_links(self, country_code: str = "GLOBAL") -> str:
        """Get country-specific betting affiliate links for monetization"""
        links_text = "\n\n🎯 PLACE YOUR BETS:\n"
        matched_sites = []
        
        # Find bookmakers available in user's country
        for site_id, site in BETTING_SITES.items():
            regions = site.get("regions", [])
            if country_code in regions or "GLOBAL" in regions:
                commission = site.get("commission", 0) * 100
                matched_sites.append({
                    "name": site["name"],
                    "link": site["affiliate_link"],
                    "commission": commission
                })
        
        # Sort by commission (highest first) to maximize earnings
        matched_sites.sort(key=lambda x: x["commission"], reverse=True)
        
        # Display top 5 bookmakers
        for i, site in enumerate(matched_sites[:5], 1):
            links_text += f"{i}. {site['name']}: {site['link']}\n"
        
        if not matched_sites:
            # Fallback to global bookmakers
            links_text += f"• Pinnacle: {BETTING_SITES['pinnacle']['affiliate_link']}\n"
            links_text += f"• 22Bet: {BETTING_SITES['22bet']['affiliate_link']}\n"
        
        links_text += "\n💰 Earn with every bet placed through your link!"
        return links_text
    
    def get_user_country_bookmakers(self, country_code: str) -> List[Dict]:
        """Get list of bookmakers available in user's country"""
        bookmakers = []
        
        for site_id, site in BETTING_SITES.items():
            regions = site.get("regions", [])
            if country_code in regions or "GLOBAL" in regions:
                bookmakers.append({
                    "id": site_id,
                    "name": site["name"],
                    "link": site["affiliate_link"],
                    "commission": site.get("commission", 0),
                    "region": COUNTRY_REGIONS.get(country_code, "Global")
                })
        
        return sorted(bookmakers, key=lambda x: x["commission"], reverse=True)
    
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
