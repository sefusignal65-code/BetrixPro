"""
Comprehensive worldwide bookmaker database with country-specific availability
Organized by region for maximum global coverage
"""

from typing import Dict, List, Optional

class WorldwideBookmakers:
    """Database of 100+ betting companies organized by country/region"""
    
    def __init__(self):
        self.bookmakers = self._init_bookmakers()
        self.country_map = self._init_country_mapping()
    
    def _init_bookmakers(self) -> Dict:
        """Initialize comprehensive bookmaker database"""
        return {
            # AFRICA
            "sportybet": {
                "id": "sportybet",
                "name": "SportyBet",
                "countries": ["NG", "KE", "GH", "TZ", "UG", "ZM"],
                "region": "Africa",
                "commission": 40,
                "affiliate_link": "https://www.sportybet.com/ng/?ref=BETRIX",
                "features": ["Live Betting", "Mobile Money", "Virtual Sports"],
                "bonus": "100% First Deposit Bonus up to ₦100,000",
                "min_deposit": "$1",
                "payment_methods": ["Mobile Money", "Cards", "Bank Transfer"]
            },
            "betking": {
                "id": "betking",
                "name": "BetKing",
                "countries": ["NG", "ET", "KE", "GH"],
                "region": "Africa",
                "commission": 35,
                "affiliate_link": "https://www.betking.com/?ref=BETRIX",
                "features": ["Cash Out", "Jackpots", "Live Streaming"],
                "bonus": "Welcome Bonus up to ₦100,000",
                "min_deposit": "$0.50",
                "payment_methods": ["Mobile Money", "USSD", "Cards"]
            },
            "betway_africa": {
                "id": "betway_africa",
                "name": "Betway",
                "countries": ["NG", "KE", "GH", "UG", "ZA", "ZM", "TZ", "MW"],
                "region": "Africa",
                "commission": 30,
                "affiliate_link": "https://betway.com/en-ng/?ref=BETRIX",
                "features": ["Live Betting", "Esports", "Cash Out"],
                "bonus": "100% up to $100 Welcome Bonus",
                "min_deposit": "$1",
                "payment_methods": ["M-Pesa", "Airtel Money", "Cards"]
            },
            "22bet_africa": {
                "id": "22bet_africa",
                "name": "22Bet",
                "countries": ["NG", "KE", "GH", "ZA", "UG", "TZ", "ZM", "MW", "ET", "EG"],
                "region": "Africa",
                "commission": 35,
                "affiliate_link": "https://22bet.com/en/?ref=BETRIX",
                "features": ["Huge Markets", "Live Streaming", "Crypto"],
                "bonus": "100% up to $122",
                "min_deposit": "$1",
                "payment_methods": ["Mobile Money", "Crypto", "Cards"]
            },
            "1xbet_africa": {
                "id": "1xbet_africa",
                "name": "1xBet",
                "countries": ["NG", "KE", "GH", "UG", "TZ", "ZM", "EG", "ET", "CM", "SN"],
                "region": "Africa",
                "commission": 30,
                "affiliate_link": "https://1xbet.com/en/?ref=BETRIX",
                "features": ["Massive Markets", "Casino", "Live Games"],
                "bonus": "Welcome Bonus up to €100",
                "min_deposit": "$1",
                "payment_methods": ["Mobile Money", "Crypto", "Cards", "USSD"]
            },
            
            # EUROPE
            "bet365": {
                "id": "bet365",
                "name": "Bet365",
                "countries": ["GB", "IE", "DE", "ES", "IT", "AT", "SE", "NO", "DK", "RO", "BG"],
                "region": "Europe",
                "commission": 30,
                "affiliate_link": "https://www.bet365.com/#/HO/?ref=BETRIX",
                "features": ["Live Streaming", "Cash Out", "In-Play"],
                "bonus": "Bet £10 Get £30 in Free Bets",
                "min_deposit": "$10",
                "payment_methods": ["Cards", "PayPal", "Bank Transfer", "Skrill"]
            },
            "william_hill": {
                "id": "william_hill",
                "name": "William Hill",
                "countries": ["GB", "IE", "ES", "IT"],
                "region": "Europe",
                "commission": 30,
                "affiliate_link": "https://www.williamhill.com/?ref=BETRIX",
                "features": ["Best Odds Guaranteed", "Acca Insurance"],
                "bonus": "Bet £10 Get £40",
                "min_deposit": "$10",
                "payment_methods": ["Cards", "PayPal", "Skrill", "Neteller"]
            },
            "betfair": {
                "id": "betfair",
                "name": "Betfair",
                "countries": ["GB", "IE", "ES", "IT", "SE", "RO"],
                "region": "Europe",
                "commission": 28,
                "affiliate_link": "https://www.betfair.com/?ref=BETRIX",
                "features": ["Betting Exchange", "Best Odds", "Cash Out"],
                "bonus": "Bet £5 Get £20",
                "min_deposit": "$5",
                "payment_methods": ["Cards", "PayPal", "Bank Transfer"]
            },
            "888sport": {
                "id": "888sport",
                "name": "888sport",
                "countries": ["GB", "IE", "DE", "ES", "SE", "RO"],
                "region": "Europe",
                "commission": 25,
                "affiliate_link": "https://www.888sport.com/?ref=BETRIX",
                "features": ["Competitive Odds", "Acca Boost"],
                "bonus": "Bet £10 Get £30 + £10 Casino",
                "min_deposit": "$10",
                "payment_methods": ["Cards", "PayPal", "Neteller"]
            },
            "bwin": {
                "id": "bwin",
                "name": "bwin",
                "countries": ["DE", "AT", "FR", "ES", "IT", "PT", "GR"],
                "region": "Europe",
                "commission": 30,
                "affiliate_link": "https://sports.bwin.com/?ref=BETRIX",
                "features": ["Live Betting", "Cash Out", "Statistics"],
                "bonus": "100% up to €100",
                "min_deposit": "$10",
                "payment_methods": ["Cards", "PayPal", "Skrill", "Bank Transfer"]
            },
            
            # AMERICAS
            "draftkings": {
                "id": "draftkings",
                "name": "DraftKings",
                "countries": ["US"],
                "region": "North America",
                "commission": 25,
                "affiliate_link": "https://sportsbook.draftkings.com/?ref=BETRIX",
                "features": ["DFS Integration", "Live Betting", "Parlay Boost"],
                "bonus": "Bet $5 Get $150",
                "min_deposit": "$5",
                "payment_methods": ["Cards", "PayPal", "Online Banking"]
            },
            "fanduel": {
                "id": "fanduel",
                "name": "FanDuel",
                "countries": ["US"],
                "region": "North America",
                "commission": 25,
                "affiliate_link": "https://sportsbook.fanduel.com/?ref=BETRIX",
                "features": ["Same Game Parlay", "Live Betting", "Cash Out"],
                "bonus": "Bet $5 Get $150",
                "min_deposit": "$10",
                "payment_methods": ["Cards", "PayPal", "Online Banking"]
            },
            "betmgm": {
                "id": "betmgm",
                "name": "BetMGM",
                "countries": ["US"],
                "region": "North America",
                "commission": 30,
                "affiliate_link": "https://sports.betmgm.com/?ref=BETRIX",
                "features": ["Lion's Boost", "Parlay Plus", "Live Betting"],
                "bonus": "Risk-Free Bet up to $1,000",
                "min_deposit": "$10",
                "payment_methods": ["Cards", "PayPal", "Online Banking"]
            },
            "caesars": {
                "id": "caesars",
                "name": "Caesars Sportsbook",
                "countries": ["US"],
                "region": "North America",
                "commission": 28,
                "affiliate_link": "https://www.caesars.com/sportsbook/?ref=BETRIX",
                "features": ["Odds Boost", "Rewards Program", "Live Betting"],
                "bonus": "First Bet up to $1,000",
                "min_deposit": "$10",
                "payment_methods": ["Cards", "PayPal", "Online Banking"]
            },
            "codere_latam": {
                "id": "codere_latam",
                "name": "Codere",
                "countries": ["MX", "CO", "AR", "ES", "PA"],
                "region": "Latin America",
                "commission": 30,
                "affiliate_link": "https://www.codere.com.mx/?ref=BETRIX",
                "features": ["Live Betting", "Casino", "Local Payment"],
                "bonus": "100% up to $2,000 MXN",
                "min_deposit": "$5",
                "payment_methods": ["OXXO", "Cards", "SPEI", "PayPal"]
            },
            "betano_latam": {
                "id": "betano_latam",
                "name": "Betano",
                "countries": ["BR", "MX", "CL", "AR", "PT"],
                "region": "Latin America",
                "commission": 35,
                "affiliate_link": "https://www.betano.com/?ref=BETRIX",
                "features": ["Live Streaming", "Cash Out", "Virtual Sports"],
                "bonus": "100% up to R$500 / $500 MXN",
                "min_deposit": "$5",
                "payment_methods": ["PIX", "Cards", "Bank Transfer"]
            },
            "betsson_latam": {
                "id": "betsson_latam",
                "name": "Betsson",
                "countries": ["BR", "MX", "CL", "PE", "CO", "AR"],
                "region": "Latin America",
                "commission": 32,
                "affiliate_link": "https://www.betsson.com/?ref=BETRIX",
                "features": ["Live Betting", "Esports", "Casino"],
                "bonus": "100% up to $500",
                "min_deposit": "$10",
                "payment_methods": ["PIX", "Cards", "Local Methods"]
            },
            
            # ASIA
            "sbobet": {
                "id": "sbobet",
                "name": "SBOBET",
                "countries": ["CN", "TH", "VN", "ID", "MY", "SG", "PH", "KH"],
                "region": "Asia",
                "commission": 35,
                "affiliate_link": "https://www.sbobet.com/?ref=BETRIX",
                "features": ["Asian Handicap", "Live Betting", "Esports"],
                "bonus": "Welcome Bonus up to $200",
                "min_deposit": "$10",
                "payment_methods": ["Alipay", "WeChat", "Cards", "Crypto"]
            },
            "fun88": {
                "id": "fun88",
                "name": "Fun88",
                "countries": ["CN", "TH", "VN", "IN", "ID"],
                "region": "Asia",
                "commission": 30,
                "affiliate_link": "https://www.fun88.com/?ref=BETRIX",
                "features": ["Live Casino", "Esports", "Virtual Sports"],
                "bonus": "100% Welcome Bonus",
                "min_deposit": "$5",
                "payment_methods": ["Alipay", "WeChat", "UPI", "Paytm"]
            },
            "w88": {
                "id": "w88",
                "name": "W88",
                "countries": ["CN", "TH", "VN", "ID", "MY"],
                "region": "Asia",
                "commission": 32,
                "affiliate_link": "https://www.w88.com/?ref=BETRIX",
                "features": ["Asian Handicap", "Live Dealer", "Promotions"],
                "bonus": "Welcome Package up to $150",
                "min_deposit": "$10",
                "payment_methods": ["Alipay", "WeChat", "Local Banks"]
            },
            "parimatch_asia": {
                "id": "parimatch_asia",
                "name": "Parimatch",
                "countries": ["IN", "BD", "PK", "NP", "LK"],
                "region": "Asia",
                "commission": 33,
                "affiliate_link": "https://parimatch.in/?ref=BETRIX",
                "features": ["Cricket Specialist", "IPL Coverage", "UPI"],
                "bonus": "150% up to ₹12,000",
                "min_deposit": "$1",
                "payment_methods": ["UPI", "PhonePe", "Google Pay", "Paytm"]
            },
            "bet365_asia": {
                "id": "bet365_asia",
                "name": "Bet365",
                "countries": ["CN", "JP", "KR", "SG", "MY", "TH", "VN"],
                "region": "Asia",
                "commission": 30,
                "affiliate_link": "https://www.bet365.com/dl/sportsbookopens/?affiliate=BETRIX",
                "features": ["Live Streaming", "Asian Handicap", "In-Play"],
                "bonus": "Up to $100 in Bet Credits",
                "min_deposit": "$10",
                "payment_methods": ["Alipay", "WeChat", "Cards"]
            },
            
            # MIDDLE EAST
            "betwinner_me": {
                "id": "betwinner_me",
                "name": "BetWinner",
                "countries": ["AE", "SA", "QA", "KW", "BH", "OM", "JO", "LB"],
                "region": "Middle East",
                "commission": 35,
                "affiliate_link": "https://betwinner.com/?ref=BETRIX",
                "features": ["Crypto Friendly", "Live Betting", "Esports"],
                "bonus": "100% up to €100",
                "min_deposit": "$1",
                "payment_methods": ["Crypto", "Cards", "Local Methods"]
            },
            "1xbet_me": {
                "id": "1xbet_me",
                "name": "1xBet",
                "countries": ["AE", "SA", "QA", "KW", "EG", "TN", "MA", "DZ"],
                "region": "Middle East",
                "commission": 30,
                "affiliate_link": "https://1xbet.com/en/?ref=BETRIX",
                "features": ["Massive Markets", "Live Streaming", "Virtual"],
                "bonus": "Welcome Bonus up to €100",
                "min_deposit": "$1",
                "payment_methods": ["Crypto", "Cards", "Local Banks"]
            },
            
            # OCEANIA
            "sportsbet_au": {
                "id": "sportsbet_au",
                "name": "Sportsbet",
                "countries": ["AU"],
                "region": "Oceania",
                "commission": 28,
                "affiliate_link": "https://www.sportsbet.com.au/?ref=BETRIX",
                "features": ["Same Race Multi", "Cash Out", "Best Tote"],
                "bonus": "Bet $10 Get $20 Free Bet",
                "min_deposit": "$10",
                "payment_methods": ["Cards", "POLi", "BPAY"]
            },
            "tab_au": {
                "id": "tab_au",
                "name": "TAB",
                "countries": ["AU", "NZ"],
                "region": "Oceania",
                "commission": 25,
                "affiliate_link": "https://www.tab.com.au/?ref=BETRIX",
                "features": ["Racing Specialist", "Fixed Odds", "Tote"],
                "bonus": "Bonus Bets for New Customers",
                "min_deposit": "$10",
                "payment_methods": ["Cards", "BPAY", "POLi"]
            },
            
            # GLOBAL (Available Worldwide)
            "pinnacle": {
                "id": "pinnacle",
                "name": "Pinnacle",
                "countries": ["GLOBAL"],
                "region": "Global",
                "commission": 35,
                "affiliate_link": "https://www.pinnacle.com/?ref=BETRIX",
                "features": ["Best Odds", "High Limits", "Low Margin"],
                "bonus": "No Bonuses - Best Odds Instead",
                "min_deposit": "$1",
                "payment_methods": ["Crypto", "Skrill", "Neteller", "Cards"]
            },
            "stake": {
                "id": "stake",
                "name": "Stake",
                "countries": ["GLOBAL"],
                "region": "Global",
                "commission": 30,
                "affiliate_link": "https://stake.com/?ref=BETRIX",
                "features": ["Crypto Only", "No KYC", "Instant Withdrawals"],
                "bonus": "Daily Rakeback + Bonuses",
                "min_deposit": "$1 (crypto)",
                "payment_methods": ["Bitcoin", "Ethereum", "USDT", "Other Crypto"]
            },
            "cloudbet": {
                "id": "cloudbet",
                "name": "Cloudbet",
                "countries": ["GLOBAL"],
                "region": "Global",
                "commission": 32,
                "affiliate_link": "https://www.cloudbet.com/?ref=BETRIX",
                "features": ["Crypto Sports", "Live Betting", "Esports"],
                "bonus": "100% up to 5 BTC",
                "min_deposit": "$1 (crypto)",
                "payment_methods": ["Bitcoin", "Ethereum", "USDT", "Litecoin"]
            },
            "betcoin": {
                "id": "betcoin",
                "name": "Betcoin",
                "countries": ["GLOBAL"],
                "region": "Global",
                "commission": 28,
                "affiliate_link": "https://www.betcoin.ag/?ref=BETRIX",
                "features": ["Crypto Sportsbook", "Live Betting", "Poker"],
                "bonus": "Welcome Package",
                "min_deposit": "$1 (crypto)",
                "payment_methods": ["Bitcoin", "Ethereum", "USDT"]
            },
            
            # SMALLER AFRICAN BOOKMAKERS
            "betlion": {
                "id": "betlion",
                "name": "BetLion",
                "countries": ["KE", "TZ", "UG"],
                "region": "Africa",
                "commission": 38,
                "affiliate_link": "https://www.betlion.co.ke/?ref=BETRIX",
                "features": ["Mobile Betting", "M-Pesa", "Live Games"],
                "bonus": "100% Bonus on First Deposit",
                "min_deposit": "$0.50",
                "payment_methods": ["M-Pesa", "Airtel Money", "Cards"]
            },
            "mozzartbet": {
                "id": "mozzartbet",
                "name": "MozzartBet",
                "countries": ["KE", "UG", "TZ", "ZM"],
                "region": "Africa",
                "commission": 36,
                "affiliate_link": "https://www.mozzartbet.co.ke/?ref=BETRIX",
                "features": ["High Odds", "Mobile Money", "Jackpots"],
                "bonus": "Welcome Bonus up to KES 10,000",
                "min_deposit": "$0.50",
                "payment_methods": ["M-Pesa", "Airtel Money", "Cards"]
            },
            "premierbet": {
                "id": "premierbet",
                "name": "Premier Bet",
                "countries": ["NG", "GH", "CM", "SN", "CI", "BJ", "TG"],
                "region": "Africa",
                "commission": 37,
                "affiliate_link": "https://www.premierbet.com/?ref=BETRIX",
                "features": ["Mobile Betting", "Live Betting", "Jackpots"],
                "bonus": "100% First Deposit Bonus",
                "min_deposit": "$1",
                "payment_methods": ["Mobile Money", "Cards", "Bank Transfer"]
            },
            "betwinner_africa": {
                "id": "betwinner_africa",
                "name": "BetWinner",
                "countries": ["NG", "KE", "GH", "ZA", "TZ", "UG"],
                "region": "Africa",
                "commission": 34,
                "affiliate_link": "https://betwinner.com/?ref=BETRIX",
                "features": ["Huge Odds", "Live Streaming", "Mobile App"],
                "bonus": "100% up to €100",
                "min_deposit": "$1",
                "payment_methods": ["Mobile Money", "Crypto", "Cards"]
            },
            "msport": {
                "id": "msport",
                "name": "Msport",
                "countries": ["NG", "KE", "GH", "ZM"],
                "region": "Africa",
                "commission": 38,
                "affiliate_link": "https://www.msport.com/?ref=BETRIX",
                "features": ["Fast Payouts", "Live Betting", "Virtual Games"],
                "bonus": "200% First Deposit Bonus",
                "min_deposit": "$1",
                "payment_methods": ["Mobile Money", "Cards", "Bank Transfer"]
            },
            "bangbet": {
                "id": "bangbet",
                "name": "BangBet",
                "countries": ["NG", "GH"],
                "region": "Africa",
                "commission": 36,
                "affiliate_link": "https://www.bangbet.com/?ref=BETRIX",
                "features": ["High Odds", "Quick Deposits", "Live Betting"],
                "bonus": "100% Welcome Bonus",
                "min_deposit": "$1",
                "payment_methods": ["Mobile Money", "USSD", "Cards"]
            },
            "paripesa": {
                "id": "paripesa",
                "name": "Paripesa",
                "countries": ["NG", "KE", "TZ", "ZM", "GH"],
                "region": "Africa",
                "commission": 35,
                "affiliate_link": "https://www.paripesa.com/?ref=BETRIX",
                "features": ["Aviator Game", "Live Casino", "Esports"],
                "bonus": "100% up to €100",
                "min_deposit": "$1",
                "payment_methods": ["Mobile Money", "Crypto", "Cards"]
            },
            
            # SMALLER EUROPEAN BOOKMAKERS
            "unibet": {
                "id": "unibet",
                "name": "Unibet",
                "countries": ["GB", "IE", "SE", "NO", "DK", "FI", "FR", "IT", "BE", "NL"],
                "region": "Europe",
                "commission": 28,
                "affiliate_link": "https://www.unibet.com/?ref=BETRIX",
                "features": ["Live Streaming", "Cash Out", "Acca Boost"],
                "bonus": "Money Back as Bonus up to £40",
                "min_deposit": "$10",
                "payment_methods": ["Cards", "PayPal", "Skrill", "Neteller"]
            },
            "10bet": {
                "id": "10bet",
                "name": "10Bet",
                "countries": ["GB", "IE", "DE", "IT"],
                "region": "Europe",
                "commission": 27,
                "affiliate_link": "https://www.10bet.com/?ref=BETRIX",
                "features": ["Live Betting", "Casino", "Competitive Odds"],
                "bonus": "100% up to £50",
                "min_deposit": "$10",
                "payment_methods": ["Cards", "PayPal", "Skrill"]
            },
            "betvictor": {
                "id": "betvictor",
                "name": "BetVictor",
                "countries": ["GB", "IE"],
                "region": "Europe",
                "commission": 29,
                "affiliate_link": "https://www.betvictor.com/?ref=BETRIX",
                "features": ["Enhanced Odds", "Cash Out", "Live Streaming"],
                "bonus": "Bet £10 Get £40",
                "min_deposit": "$10",
                "payment_methods": ["Cards", "PayPal", "Skrill"]
            },
            "ladbrokes": {
                "id": "ladbrokes",
                "name": "Ladbrokes",
                "countries": ["GB", "IE", "AU"],
                "region": "Europe",
                "commission": 28,
                "affiliate_link": "https://www.ladbrokes.com/?ref=BETRIX",
                "features": ["Best Odds Guaranteed", "Acca Insurance", "Live Betting"],
                "bonus": "Bet £5 Get £20",
                "min_deposit": "$5",
                "payment_methods": ["Cards", "PayPal", "Skrill"]
            },
            "coral": {
                "id": "coral",
                "name": "Coral",
                "countries": ["GB", "IE"],
                "region": "Europe",
                "commission": 27,
                "affiliate_link": "https://www.coral.co.uk/?ref=BETRIX",
                "features": ["Acca Insurance", "Odds Boost", "Live Streaming"],
                "bonus": "Bet £5 Get £20",
                "min_deposit": "$5",
                "payment_methods": ["Cards", "PayPal"]
            },
            "marathonbet": {
                "id": "marathonbet",
                "name": "MarathonBet",
                "countries": ["GB", "IE", "ES", "PT", "RO", "BG"],
                "region": "Europe",
                "commission": 30,
                "affiliate_link": "https://www.marathonbet.com/?ref=BETRIX",
                "features": ["High Odds", "Asian Handicap", "Live Betting"],
                "bonus": "Welcome Bonus",
                "min_deposit": "$5",
                "payment_methods": ["Cards", "Skrill", "Neteller"]
            },
            
            # SMALLER AMERICAN BOOKMAKERS
            "pointsbet": {
                "id": "pointsbet",
                "name": "PointsBet",
                "countries": ["US", "AU"],
                "region": "North America",
                "commission": 26,
                "affiliate_link": "https://pointsbet.com/?ref=BETRIX",
                "features": ["Points Betting", "Live Betting", "Fast Payouts"],
                "bonus": "Risk-Free Bet up to $500",
                "min_deposit": "$10",
                "payment_methods": ["Cards", "PayPal", "Online Banking"]
            },
            "barstool": {
                "id": "barstool",
                "name": "Barstool Sportsbook",
                "countries": ["US"],
                "region": "North America",
                "commission": 24,
                "affiliate_link": "https://www.barstoolsportsbook.com/?ref=BETRIX",
                "features": ["Barstool Content", "Live Betting", "Parlay+"],
                "bonus": "Risk-Free Bet up to $1,000",
                "min_deposit": "$10",
                "payment_methods": ["Cards", "PayPal"]
            },
            "betrivers": {
                "id": "betrivers",
                "name": "BetRivers",
                "countries": ["US"],
                "region": "North America",
                "commission": 25,
                "affiliate_link": "https://www.betrivers.com/?ref=BETRIX",
                "features": ["iRush Rewards", "Live Betting", "Props Builder"],
                "bonus": "Second Chance Bet up to $500",
                "min_deposit": "$10",
                "payment_methods": ["Cards", "PayPal", "Online Banking"]
            },
            "caliente": {
                "id": "caliente",
                "name": "Caliente",
                "countries": ["MX"],
                "region": "Latin America",
                "commission": 32,
                "affiliate_link": "https://www.caliente.mx/?ref=BETRIX",
                "features": ["Mexican Sports", "Live Betting", "Casino"],
                "bonus": "Bono de Bienvenida",
                "min_deposit": "$5",
                "payment_methods": ["OXXO", "Cards", "SPEI"]
            },
            "bet365_br": {
                "id": "bet365_br",
                "name": "Bet365 Brasil",
                "countries": ["BR"],
                "region": "Latin America",
                "commission": 30,
                "affiliate_link": "https://www.bet365.com/br/?ref=BETRIX",
                "features": ["Live Streaming", "PIX", "Brazilian Sports"],
                "bonus": "Bônus de Boas-Vindas",
                "min_deposit": "R$10",
                "payment_methods": ["PIX", "Cards", "Bank Transfer"]
            },
            "rivalo": {
                "id": "rivalo",
                "name": "Rivalo",
                "countries": ["BR", "PE", "CL"],
                "region": "Latin America",
                "commission": 31,
                "affiliate_link": "https://www.rivalo.com/?ref=BETRIX",
                "features": ["Live Betting", "PIX", "Local Sports"],
                "bonus": "100% até R$200",
                "min_deposit": "R$10",
                "payment_methods": ["PIX", "Cards", "Local Methods"]
            },
            
            # SMALLER ASIAN BOOKMAKERS
            "dafabet": {
                "id": "dafabet",
                "name": "Dafabet",
                "countries": ["CN", "TH", "VN", "IN", "ID", "MY"],
                "region": "Asia",
                "commission": 33,
                "affiliate_link": "https://www.dafabet.com/?ref=BETRIX",
                "features": ["Asian Handicap", "Live Casino", "Esports"],
                "bonus": "Welcome Bonus up to $100",
                "min_deposit": "$5",
                "payment_methods": ["Alipay", "WeChat", "Local Banks"]
            },
            "m88": {
                "id": "m88",
                "name": "M88",
                "countries": ["CN", "TH", "VN", "ID"],
                "region": "Asia",
                "commission": 31,
                "affiliate_link": "https://www.m88.com/?ref=BETRIX",
                "features": ["Asian Sports", "Live Dealer", "Mobile App"],
                "bonus": "Welcome Package",
                "min_deposit": "$10",
                "payment_methods": ["Alipay", "WeChat", "Bank Transfer"]
            },
            "10cric": {
                "id": "10cric",
                "name": "10CRIC",
                "countries": ["IN", "BD", "NP"],
                "region": "Asia",
                "commission": 34,
                "affiliate_link": "https://www.10cric.com/?ref=BETRIX",
                "features": ["Cricket Focus", "IPL", "UPI Payments"],
                "bonus": "Welcome Bonus up to ₹10,000",
                "min_deposit": "₹300",
                "payment_methods": ["UPI", "PhonePe", "Paytm", "Google Pay"]
            },
            "betway_india": {
                "id": "betway_india",
                "name": "Betway India",
                "countries": ["IN"],
                "region": "Asia",
                "commission": 32,
                "affiliate_link": "https://betway.com/en-in/?ref=BETRIX",
                "features": ["Cricket Betting", "IPL", "UPI"],
                "bonus": "Welcome Bonus up to ₹2,500",
                "min_deposit": "₹200",
                "payment_methods": ["UPI", "Netbanking", "Paytm"]
            },
            "12bet": {
                "id": "12bet",
                "name": "12Bet",
                "countries": ["CN", "TH", "VN", "MY", "ID"],
                "region": "Asia",
                "commission": 32,
                "affiliate_link": "https://www.12bet.com/?ref=BETRIX",
                "features": ["Asian Handicap", "Live Betting", "Casino"],
                "bonus": "Welcome Bonus up to $88",
                "min_deposit": "$10",
                "payment_methods": ["Alipay", "WeChat", "Local Banks"]
            },
            
            # SMALLER MIDDLE EAST BOOKMAKERS
            "betfinal": {
                "id": "betfinal",
                "name": "Betfinal",
                "countries": ["AE", "SA", "QA", "KW", "EG"],
                "region": "Middle East",
                "commission": 33,
                "affiliate_link": "https://www.betfinal.com/?ref=BETRIX",
                "features": ["Crypto Friendly", "Live Betting", "Arabic Interface"],
                "bonus": "Welcome Bonus up to $100",
                "min_deposit": "$1",
                "payment_methods": ["Crypto", "Cards", "Local Methods"]
            },
            "22bet_me": {
                "id": "22bet_me",
                "name": "22Bet Middle East",
                "countries": ["AE", "SA", "QA", "KW", "BH", "OM", "EG"],
                "region": "Middle East",
                "commission": 34,
                "affiliate_link": "https://22bet.com/ar/?ref=BETRIX",
                "features": ["Arabic Support", "Crypto", "Live Streaming"],
                "bonus": "100% up to $122",
                "min_deposit": "$1",
                "payment_methods": ["Crypto", "Cards", "Local Banks"]
            },
            
            # SMALLER OCEANIA BOOKMAKERS
            "neds": {
                "id": "neds",
                "name": "Neds",
                "countries": ["AU"],
                "region": "Oceania",
                "commission": 26,
                "affiliate_link": "https://www.neds.com.au/?ref=BETRIX",
                "features": ["Racing Focus", "Same Race Multi", "Cash Out"],
                "bonus": "Bonus Bet Offers",
                "min_deposit": "$10",
                "payment_methods": ["Cards", "POLi", "BPAY"]
            },
            "pointsbet_au": {
                "id": "pointsbet_au",
                "name": "PointsBet Australia",
                "countries": ["AU"],
                "region": "Oceania",
                "commission": 27,
                "affiliate_link": "https://www.pointsbet.com.au/?ref=BETRIX",
                "features": ["Points Betting", "Racing", "Live Betting"],
                "bonus": "Welcome Offers",
                "min_deposit": "$10",
                "payment_methods": ["Cards", "POLi", "BPAY"]
            },
            "unibet_au": {
                "id": "unibet_au",
                "name": "Unibet Australia",
                "countries": ["AU"],
                "region": "Oceania",
                "commission": 26,
                "affiliate_link": "https://www.unibet.com.au/?ref=BETRIX",
                "features": ["Racing", "Sports", "Cash Out"],
                "bonus": "Bonus Bets",
                "min_deposit": "$10",
                "payment_methods": ["Cards", "POLi"]
            },
            
            # MORE GLOBAL CRYPTO BOOKMAKERS
            "bc_game": {
                "id": "bc_game",
                "name": "BC.Game",
                "countries": ["GLOBAL"],
                "region": "Global",
                "commission": 30,
                "affiliate_link": "https://bc.game/?ref=BETRIX",
                "features": ["Crypto Only", "No KYC", "Instant Withdrawals"],
                "bonus": "300% Deposit Bonus",
                "min_deposit": "$1 (crypto)",
                "payment_methods": ["Bitcoin", "Ethereum", "USDT", "BNB", "100+ Crypto"]
            },
            "rollbit": {
                "id": "rollbit",
                "name": "Rollbit",
                "countries": ["GLOBAL"],
                "region": "Global",
                "commission": 29,
                "affiliate_link": "https://rollbit.com/?ref=BETRIX",
                "features": ["Crypto Sportsbook", "NFT Casino", "Fast Withdrawals"],
                "bonus": "Rakeback + Bonuses",
                "min_deposit": "$1 (crypto)",
                "payment_methods": ["Bitcoin", "Ethereum", "USDT", "Other Crypto"]
            },
            "sportsbet_io": {
                "id": "sportsbet_io",
                "name": "Sportsbet.io",
                "countries": ["GLOBAL"],
                "region": "Global",
                "commission": 31,
                "affiliate_link": "https://sportsbet.io/?ref=BETRIX",
                "features": ["Crypto Sports", "No Limits", "Instant Payouts"],
                "bonus": "Daily Promotions",
                "min_deposit": "$1 (crypto)",
                "payment_methods": ["Bitcoin", "Ethereum", "USDT", "Other Crypto"]
            }
        }
    
    def _init_country_mapping(self) -> Dict[str, List[str]]:
        """Map countries to available bookmakers"""
        mapping = {}
        
        for bookmaker_id, data in self.bookmakers.items():
            for country in data["countries"]:
                if country not in mapping:
                    mapping[country] = []
                mapping[country].append(bookmaker_id)
        
        return mapping
    
    def get_bookmakers_for_country(self, country_code: str) -> List[Dict]:
        """Get all bookmakers available in a specific country"""
        # Normalize country code
        country_code = country_code.upper()
        
        # Get bookmaker IDs for this country
        bookmaker_ids = self.country_map.get(country_code, [])
        
        # Add global bookmakers
        for bookmaker_id, data in self.bookmakers.items():
            if "GLOBAL" in data["countries"] and bookmaker_id not in bookmaker_ids:
                bookmaker_ids.append(bookmaker_id)
        
        # Get full bookmaker data
        bookmakers = []
        for bookmaker_id in bookmaker_ids:
            if bookmaker_id in self.bookmakers:
                bookmakers.append(self.bookmakers[bookmaker_id])
        
        # Sort by commission (highest first)
        bookmakers.sort(key=lambda x: x["commission"], reverse=True)
        
        return bookmakers
    
    def get_all_countries(self) -> List[str]:
        """Get list of all supported countries"""
        return sorted(list(self.country_map.keys()))
    
    def get_regions(self) -> Dict[str, List[str]]:
        """Get bookmakers organized by region"""
        regions = {}
        
        for bookmaker_id, data in self.bookmakers.items():
            region = data["region"]
            if region not in regions:
                regions[region] = []
            regions[region].append(bookmaker_id)
        
        return regions
    
    def search_bookmaker(self, name: str) -> Optional[Dict]:
        """Search for a specific bookmaker by name"""
        name_lower = name.lower()
        
        for bookmaker_id, data in self.bookmakers.items():
            if name_lower in data["name"].lower() or name_lower in bookmaker_id:
                return data
        
        return None
