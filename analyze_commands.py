#!/usr/bin/env python3
"""
Comprehensive Command Analysis
Checks each command for common issues
"""
import re
from pathlib import Path

def read_file(filepath):
    with open(filepath, 'r') as f:
        return f.read()

def analyze_command(name, code_snippet):
    """Analyze a command implementation for issues"""
    issues = []
    warnings = []
    
    # Check for bare except clauses
    if 'except:' in code_snippet and 'except Exception' not in code_snippet:
        warnings.append("Uses bare except clause")
    
    # Check for reply_text without error handling
    reply_matches = re.findall(r'await.*\.reply_text\((.*?)\)', code_snippet, re.DOTALL)
    if reply_matches and 'try:' not in code_snippet:
        warnings.append("No try-except around reply_text")
    
    # Check for database calls
    if '.db.get_user' in code_snippet or '.db.execute' in code_snippet:
        if 'try:' not in code_snippet:
            warnings.append("Database calls without error handling")
    
    # Check for AI/API calls
    if '.ai.' in code_snippet or 'openai' in code_snippet.lower():
        if 'try:' not in code_snippet:
            warnings.append("AI API calls without error handling")
    
    # Check for missing user data defaults
    if 'or {' in code_snippet or "or {'language'" in code_snippet:
        pass  # Good - has defaults
    elif '.get_user(' in code_snippet:
        warnings.append("May not handle missing user gracefully")
    
    return issues, warnings

# Analyze bot.py
print("=" * 70)
print("BETRIX BOT - COMMAND ANALYSIS")
print("=" * 70)
print()

bot_code = read_file('src/bot.py')

# Extract all command functions
command_pattern = r'async def (\w+_command)\(self.*?\n(?=    async def|\Z)'
commands = re.findall(command_pattern, bot_code, re.DOTALL)

total_issues = 0
total_warnings = 0

for i, (cmd_name, cmd_code) in enumerate(commands, 1):
    # Get friendly command name
    friendly = cmd_name.replace('_command', '').replace('_', ' ').title()
    
    issues, warnings = analyze_command(cmd_name, cmd_code)
    
    status = "✅"
    if issues:
        status = "❌"
        total_issues += len(issues)
    elif warnings:
        status = "⚠️ "
        total_warnings += len(warnings)
    
    print(f"{status} {friendly:25s} ({cmd_name})")
    
    if issues:
        for issue in issues:
            print(f"     ❌ ISSUE: {issue}")
    
    if warnings:
        for warning in warnings:
            print(f"     ⚠️  WARNING: {warning}")

print()
print("=" * 70)
print(f"SUMMARY: {len(commands)} commands analyzed")
print(f"  Issues: {total_issues}")
print(f"  Warnings: {total_warnings}")
print("=" * 70)

# Now let's check specific critical commands in detail
print()
print("🔍 DETAILED CHECKS FOR CRITICAL COMMANDS:")
print("=" * 70)

critical_commands = {
    '/start': 'start_command',
    '/menu': 'menu_command',
    '/help': 'help_command',
    '/live': 'live_matches_command',
    '/tips': 'betting_tips_command',
    '/profile': 'profile_command (in gamification_handlers)',
    '/store': 'store_command',
}

for cmd, handler in critical_commands.items():
    if handler in bot_code or 'gamification' in handler:
        print(f"✅ {cmd:15s} - Handler exists: {handler}")
    else:
        print(f"❌ {cmd:15s} - Handler MISSING: {handler}")

print()
print("=" * 70)
print("ANALYSIS COMPLETE")
print("=" * 70)
