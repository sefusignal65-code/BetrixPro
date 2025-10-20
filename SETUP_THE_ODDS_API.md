# The Odds API Setup Guide

## Why You Need This

Your BETRIX bot currently uses **demonstration data** for odds and betting tips. To enable **real-time live odds** from 50+ bookmakers worldwide, you need to get a free API key from The Odds API.

## ✨ What You Get (FREE Tier)

- **500 requests per month** - Completely FREE
- **Live odds** from 50+ bookmakers
- **30+ sports** worldwide
- **Multiple markets**: Moneyline (h2h), Spreads, Totals
- **Real-time updates**

---

## 🚀 Quick Setup (5 Minutes)

### Step 1: Get Your Free API Key

1. Visit: **https://the-odds-api.com/**
2. Click "**Get API Key**" or "**Sign Up Free**"
3. Enter your email address
4. Verify your email
5. Copy your API key (looks like: `a1b2c3d4e5f6g7h8i9j0`)

### Step 2: Add API Key to Replit Secrets

1. In your Replit project, click **"Tools"** in the left sidebar
2. Click **"Secrets"**
3. Click **"+ New Secret"**
4. Enter:
   - **Key**: `THE_ODDS_API_KEY`
   - **Value**: (paste your API key here)
5. Click **"Add Secret"**

### Step 3: Restart Your Bot

1. Click the **"Stop"** button (if running)
2. Click the **"Run"** button
3. Check the console logs - you should see:
   ```
   ✅ Using The Odds API (real-time data)
   ```

---

## 📊 What Changes After Setup

### BEFORE (Demonstration Data):
```
💡 Demonstration betting tips (connect real API for live analysis)
📊 Using demonstration odds data (API key required for real-time odds)
```

### AFTER (Real-Time Data):
```
✅ Using The Odds API (real-time data)
🎯 Live odds from 50+ bookmakers
```

---

## 🔍 Verify It's Working

1. Open your bot in Telegram
2. Send `/tips` command
3. You should see real-time odds with actual bookmaker names like:
   - **Bet365**: 1.95
   - **William Hill**: 2.10
   - **DraftKings**: 1.88

---

## ⚠️ Important Notes

- The **FREE tier gives you 500 requests/month**
- Each user query uses 1-3 requests (depending on sports)
- If you exceed 500 requests, the bot automatically falls back to demonstration data
- You can monitor your usage at: https://the-odds-api.com/account

---

## 🆙 Need More Requests?

If you get popular and need more than 500 requests/month:

- **$0.01 per request** for additional usage
- **Custom plans** available for high volume
- Visit https://the-odds-api.com/pricing

---

## ❓ Troubleshooting

**Still seeing demonstration data after adding key?**
1. Double-check the secret name is exactly: `THE_ODDS_API_KEY`
2. Make sure you restarted the bot
3. Check console logs for "Using The Odds API"

**Getting 401 errors?**
- Your API key might be incorrect
- Visit The Odds API dashboard to regenerate your key

**Need help?**
- The Odds API Docs: https://the-odds-api.com/liveapi/guides/v4/
- The Odds API Support: https://the-odds-api.com/contact

---

## ✅ Summary

Your bot works perfectly with or without The Odds API key! The demonstration data ensures users always get a good experience. Adding the real API key just upgrades to live, real-time odds from dozens of bookmakers worldwide.

**Get started now:** https://the-odds-api.com/
