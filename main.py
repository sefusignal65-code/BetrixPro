#!/usr/bin/env python3

import sys
import os

sys.path.insert(0, os.path.dirname(__file__))

from src.config import TELEGRAM_BOT_TOKEN, OPENAI_API_KEY

def check_api_keys():
    missing_keys = []
    
    if not TELEGRAM_BOT_TOKEN:
        missing_keys.append("TELEGRAM_BOT_TOKEN")
    if not OPENAI_API_KEY:
        missing_keys.append("OPENAI_API_KEY")
    
    if missing_keys:
        print("\n❌ BETRIX Bot Error: Missing API Keys!\n")
        print("The following environment variables are required but not set:")
        for key in missing_keys:
            print(f"  - {key}")
        
        print("\n📋 How to fix:")
        print("1. For TELEGRAM_BOT_TOKEN:")
        print("   - Open Telegram and search for @BotFather")
        print("   - Send /newbot and follow instructions")
        print("   - Copy the API token and add it to Replit Secrets")
        print("\n2. For OPENAI_API_KEY:")
        print("   - Visit platform.openai.com")
        print("   - Create account and generate API key")
        print("   - Add it to Replit Secrets")
        print("\n3. Add secrets in the Replit Secrets tab (Tools > Secrets)")
        print("\nOnce configured, the bot will start automatically.\n")
        return False
    
    return True

if __name__ == "__main__":
    if check_api_keys():
        from src.bot import BetrixBot
        bot = BetrixBot()
        bot.run()
    else:
        sys.exit(1)
