#!/usr/bin/env python3
"""
BETRIX Bot - Webhook Setup Script
Run this AFTER deploying to set up the Telegram webhook
"""
import os
import requests
from src.config import TELEGRAM_BOT_TOKEN

def set_webhook():
    """Set the Telegram webhook to the deployed URL"""
    
    # Get the Replit domain
    replit_domain = os.getenv('REPL_SLUG', 'your-app-name')
    replit_owner = os.getenv('REPL_OWNER', 'your-username')
    
    # Construct webhook URL
    webhook_url = f"https://{replit_domain}.{replit_owner}.repl.co/webhook/{TELEGRAM_BOT_TOKEN}"
    
    # Alternative: Use REPLIT_DOMAINS if available
    domains = os.getenv('REPLIT_DOMAINS')
    if domains:
        primary_domain = domains.split(',')[0]
        webhook_url = f"https://{primary_domain}/webhook/{TELEGRAM_BOT_TOKEN}"
    
    print(f"🔧 Setting Telegram webhook to: {webhook_url}")
    
    # Set webhook
    api_url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/setWebhook"
    response = requests.post(api_url, json={'url': webhook_url})
    
    if response.status_code == 200:
        result = response.json()
        if result.get('ok'):
            print("✅ Webhook set successfully!")
            print(f"📡 Webhook URL: {webhook_url}")
            
            # Get webhook info
            info_url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/getWebhookInfo"
            info_response = requests.get(info_url)
            if info_response.status_code == 200:
                webhook_info = info_response.json().get('result', {})
                print(f"\n📊 Webhook Status:")
                print(f"   URL: {webhook_info.get('url')}")
                print(f"   Pending updates: {webhook_info.get('pending_update_count', 0)}")
                if webhook_info.get('last_error_message'):
                    print(f"   ⚠️  Last error: {webhook_info.get('last_error_message')}")
        else:
            print(f"❌ Failed to set webhook: {result.get('description')}")
    else:
        print(f"❌ API request failed with status {response.status_code}")
        print(f"   Response: {response.text}")

if __name__ == "__main__":
    print("🚀 BETRIX Bot - Webhook Setup")
    print("=" * 50)
    set_webhook()
