#!/usr/bin/env python3
"""
Automated Command Testing for BETRIX Bot
Tests all commands and reports issues
"""
import sys
import importlib.util

# Test imports
print("=" * 60)
print("BETRIX BOT - AUTOMATED COMMAND TESTING")
print("=" * 60)
print()

issues = []

def test_import(module_name, description):
    """Test if a module can be imported"""
    try:
        __import__(module_name.replace('/', '.').replace('.py', ''))
        print(f"✅ {description}")
        return True
    except Exception as e:
        print(f"❌ {description}")
        print(f"   Error: {str(e)}")
        issues.append(f"{description}: {str(e)}")
        return False

# Test core imports
print("📦 Testing Core Imports:")
print("-" * 60)
test_import("src.config", "Config module")
test_import("src.database", "Database module")
test_import("src.ai_service", "AI Service")
test_import("src.sports_service", "Sports Service")
test_import("src.payment_service", "Payment Service")
test_import("src.gamification_service", "Gamification Service")
test_import("src.bet_tracking_service", "Bet Tracking Service")
test_import("src.ai_stats_service", "AI Stats Service")
test_import("src.gamification_handlers", "Gamification Handlers")
test_import("src.worldwide_bookmakers", "Worldwide Bookmakers")
test_import("src.geo_detection", "Geo Detection")
test_import("src.translations", "Translations")
test_import("src.viral_marketing", "Viral Marketing")
test_import("src.store", "Store module")
test_import("src.admin_service", "Admin Service")

print()
print("🤖 Testing Bot Module:")
print("-" * 60)
test_import("src.bot", "Bot main module")

print()
print("=" * 60)

# Test database schema
print()
print("🗄️ Testing Database:")
print("-" * 60)
try:
    from src.database import Database
    db = Database()
    conn = db.get_connection()
    
    # Check if all required tables exist
    cursor = conn.cursor()
    tables = cursor.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall()
    table_names = [t[0] for t in tables]
    
    required_tables = [
        'users', 'betting_history', 'achievements', 'referrals', 
        'payments', 'viral_challenges', 'challenge_progress'
    ]
    
    for table in required_tables:
        if table in table_names:
            print(f"✅ Table '{table}' exists")
        else:
            print(f"❌ Table '{table}' missing")
            issues.append(f"Missing database table: {table}")
    
    conn.close()
except Exception as e:
    print(f"❌ Database test failed: {e}")
    issues.append(f"Database error: {str(e)}")

print()
print("=" * 60)

# Test command handlers exist
print()
print("📋 Checking Command Handlers:")
print("-" * 60)

try:
    from src.bot import BetrixBot
    bot_methods = dir(BetrixBot)
    
    required_commands = [
        ('start_command', '/start'),
        ('help_command', '/help'),
        ('live_matches_command', '/live'),
        ('upcoming_matches_command', '/upcoming'),
        ('betting_tips_command', '/tips'),
        ('analyze_command', '/analyze'),
        ('persona_command', '/persona'),
        ('language_command', '/language'),
        ('referral_command', '/referral'),
        ('stats_command', '/stats'),
        ('settings_command', '/settings'),
        ('bookmakers_command', '/bookmakers'),
        ('setcountry_command', '/setcountry'),
        ('joke_command', '/joke'),
        ('meme_command', '/meme'),
        ('funfact_command', '/funfact'),
        ('motivate_command', '/motivate'),
        ('roast_command', '/roast'),
        ('subscribe_command', '/subscribe'),
        ('upgrade_command', '/upgrade'),
        ('store_command', '/store'),
        ('menu_command', '/menu'),
        ('trackbet_command', '/trackbet'),
        ('wallet_command', '/wallet'),
        ('support_command', '/support'),
        ('share_command', '/share'),
        ('invite_command', '/invite'),
        ('challenge_command', '/challenge'),
        ('viral_stats_command', '/mystats'),
        ('winners_command', '/winners'),
    ]
    
    for method_name, command_name in required_commands:
        if method_name in bot_methods:
            print(f"✅ {command_name:20s} → {method_name}")
        else:
            print(f"❌ {command_name:20s} → {method_name} MISSING")
            issues.append(f"Missing command handler: {command_name}")
            
except Exception as e:
    print(f"❌ Command handler test failed: {e}")
    issues.append(f"Bot command check error: {str(e)}")

print()
print("=" * 60)

# Test gamification handlers
print()
print("🏆 Checking Gamification Handlers:")
print("-" * 60)

try:
    from src.gamification_handlers import GamificationHandlers
    gamif_methods = dir(GamificationHandlers)
    
    gamif_commands = [
        ('leaderboard_command', '/leaderboard'),
        ('achievements_command', '/achievements'),
        ('mybets_command', '/mybets'),
        ('ai_stats_command', '/ai_stats'),
        ('profile_command', '/profile'),
    ]
    
    for method_name, command_name in gamif_commands:
        if method_name in gamif_methods:
            print(f"✅ {command_name:20s} → {method_name}")
        else:
            print(f"❌ {command_name:20s} → {method_name} MISSING")
            issues.append(f"Missing gamification command: {command_name}")
            
except Exception as e:
    print(f"❌ Gamification handler test failed: {e}")
    issues.append(f"Gamification check error: {str(e)}")

print()
print("=" * 60)

# Final report
print()
if issues:
    print(f"❌ FOUND {len(issues)} ISSUES:")
    print("=" * 60)
    for i, issue in enumerate(issues, 1):
        print(f"{i}. {issue}")
else:
    print("✅ ALL TESTS PASSED!")
    print("=" * 60)
    print("All command handlers are present and modules load correctly.")

print()
print("=" * 60)
print("TESTING COMPLETE")
print("=" * 60)

sys.exit(len(issues))
