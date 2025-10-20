"""
Initialize default viral challenges for BETRIX
Run this to create sample challenges
"""

import sys
sys.path.append('.')

from src.database import Database
from src.viral_marketing import ViralMarketingService

def create_default_challenges():
    db = Database()
    viral = ViralMarketingService(db)
    
    # Challenge 1: Quick Start Challenge (7 days)
    challenge1 = viral.create_viral_challenge(
        name="🚀 Quick Start Challenge",
        description="Refer 5 friends in 7 days and win $30! Perfect for beginners.",
        reward_type="cash",
        reward_amount=30.00,
        duration_days=7
    )
    print(f"✅ Created Quick Start Challenge: {challenge1}")
    
    # Challenge 2: Growth Master Challenge (14 days)
    challenge2 = viral.create_viral_challenge(
        name="🏆 Growth Master Challenge",
        description="Top 10 referrers win prizes! 1st: $200, 2nd: $150, 3rd: $100. Bring 10+ friends to qualify.",
        reward_type="cash",
        reward_amount=200.00,
        duration_days=14
    )
    print(f"✅ Created Growth Master Challenge: {challenge2}")
    
    # Challenge 3: Viral Champion Challenge (30 days)
    challenge3 = viral.create_viral_challenge(
        name="💰 Viral Champion Challenge",
        description="Refer 25 users in 30 days = $500 bonus! Plus 30% commission on all their purchases.",
        reward_type="cash",
        reward_amount=500.00,
        duration_days=30
    )
    print(f"✅ Created Viral Champion Challenge: {challenge3}")
    
    print("\n🎉 All default challenges created successfully!")
    print("Users can now join challenges with /challenge command")

if __name__ == "__main__":
    create_default_challenges()
