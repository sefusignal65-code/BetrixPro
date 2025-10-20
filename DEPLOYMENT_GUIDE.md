# 🚀 BETRIX Deployment Guide

## ✅ **Deployment Issues FIXED!**

Your deployment configuration has been updated to resolve all the errors you encountered:

### **What Was Wrong:**
1. ❌ Multiple Telegram bot instances causing conflicts
2. ❌ Health check failures (no / endpoint)
3. ❌ Running two separate processes (main.py & website/app.py)
4. ❌ Bot using polling instead of webhooks

### **What's Fixed:**
1. ✅ **Single integrated app** - Bot now runs inside Flask app
2. ✅ **Webhook mode** - No more polling conflicts
3. ✅ **Health check endpoint** - `/health` endpoint added
4. ✅ **Autoscale deployment** - Optimized for cloud hosting
5. ✅ **Proper error handling** - Graceful fallbacks everywhere

---

## 📋 **Current Deployment Configuration**

### **Deployment Type:** Autoscale (Cloud Run)
- **Run Command:** `python3 website/app.py`
- **Port:** 5000 (forwarded to external port 80)
- **Mode:** Webhook-based (no polling)

### **What Runs in Production:**
- ✅ Flask website on port 5000
- ✅ Telegram bot (webhook mode) integrated in Flask
- ✅ All API endpoints
- ✅ Health check endpoint at `/health`

---

## 🔧 **How to Deploy**

### **Step 1: Verify Secrets**
Make sure these secrets are set in Replit Secrets:
```
TELEGRAM_BOT_TOKEN    ← Required for bot
OPENAI_API_KEY        ← Required for AI features
ADMIN_IDS             ← Your Telegram user ID(s)
SESSION_SECRET        ← Random string for Flask sessions
API_SPORTS_KEY        ← (Optional) For live sports data
```

### **Step 2: Click Deploy Button**
1. Click the **Deploy** button in Replit
2. Wait for deployment to complete
3. You'll get a public URL (e.g., `https://your-app.replit.app`)

### **Step 3: Configure Telegram Webhook**
After deployment, you need to tell Telegram where to send updates:

**Option A: Using Telegram Bot API directly**
```bash
# Replace with your actual values
curl -X POST "https://api.telegram.org/bot<YOUR_BOT_TOKEN>/setWebhook" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://your-app.replit.app/telegram-webhook"}'
```

**Option B: Using your browser**
Visit this URL (replace values):
```
https://api.telegram.org/bot<YOUR_BOT_TOKEN>/setWebhook?url=https://your-app.replit.app/telegram-webhook
```

**Verify webhook is set:**
```
https://api.telegram.org/bot<YOUR_BOT_TOKEN>/getWebhookInfo
```

---

## 🔄 **Development vs Production**

### **Development (Current Mode):**
- Runs locally with hot-reload
- Bot in webhook mode (no polling conflicts)
- Debug mode enabled
- Accessible via Replit preview

### **Production (After Deploy):**
- Runs on cloud infrastructure
- Bot handles updates via webhooks from Telegram
- Debug mode disabled
- Accessible via public URL
- Auto-scales based on traffic

---

## 🎯 **Architecture Overview**

```
┌─────────────────────────────────────────┐
│         Flask Web Application          │
│         (website/app.py)                │
│                                         │
│  ┌───────────────┐  ┌───────────────┐ │
│  │   Website     │  │  Telegram Bot │ │
│  │   Routes      │  │   (Webhook)   │ │
│  │               │  │               │ │
│  │ GET /         │  │ POST /telegram│ │
│  │ GET /health   │  │     -webhook  │ │
│  │ GET /api/*    │  │               │ │
│  └───────────────┘  └───────────────┘ │
│                                         │
│         Shared Database (SQLite)        │
└─────────────────────────────────────────┘
                    │
                    ▼
            Port 5000 (→ 80)
```

---

## 📊 **Available Endpoints**

### **Website Endpoints:**
```
GET  /                  - Homepage
GET  /health            - Health check (returns 200)
GET  /api/live-matches  - Live matches JSON
GET  /api/upcoming      - Upcoming matches JSON
GET  /api/betting-tips  - AI betting tips JSON
GET  /api/stats         - Platform statistics
GET  /api/affiliate     - Betting site links
```

### **Bot Endpoint:**
```
POST /telegram-webhook  - Telegram updates handler
```

---

## 🐛 **Troubleshooting**

### **Issue: Deployment health check fails**
**Solution:** The `/health` endpoint is now available and returns 200

### **Issue: Bot not responding**
**Checklist:**
1. ✅ Webhook configured? (Use getWebhookInfo to check)
2. ✅ TELEGRAM_BOT_TOKEN set in secrets?
3. ✅ Deployment URL correct in webhook?
4. ✅ No other bot instances running with same token?

### **Issue: "Conflict: terminated by other getUpdates request"**
**Solution:** This is fixed! The bot now uses webhooks, not polling

### **Issue: Website loads but bot doesn't work**
**Check:**
1. Verify webhook is set correctly
2. Check deployment logs for errors
3. Test webhook: `curl -X POST https://your-app.replit.app/telegram-webhook`

---

## 💡 **Production Best Practices**

### **1. Use Production WSGI Server**
For better performance in production, consider using Gunicorn:

```bash
# Install gunicorn
pip install gunicorn

# Update deployment run command to:
gunicorn --bind 0.0.0.0:5000 --workers 4 website.app:app
```

### **2. Environment Variables**
The app automatically detects deployment mode:
- `REPL_DEPLOYMENT=true` → Production mode (set automatically by Replit)

### **3. Database Backups**
Your SQLite database is in `betrix.db`. Consider:
- Regular backups before major updates
- Using Replit's database service for production

### **4. Monitor Logs**
Check deployment logs regularly:
- Webhook errors
- API rate limits
- Database issues

---

## 🎉 **You're Ready to Deploy!**

Your BETRIX platform is now configured correctly for deployment:

**What to do next:**
1. ✅ Click **Deploy** button in Replit
2. ✅ Wait for deployment to complete
3. ✅ Copy your deployment URL
4. ✅ Set Telegram webhook using the URL
5. ✅ Test your bot on Telegram
6. ✅ Share your website URL with users!

---

## 📞 **Need Help?**

**Webhook not working?**
- Check logs: `Deployment` tab → `Logs`
- Verify webhook: Visit the getWebhookInfo URL
- Test endpoint: Send POST to `/telegram-webhook`

**Health check failing?**
- Visit: `https://your-app.replit.app/health`
- Should return: `{"status": "healthy", "service": "BETRIX"}`

**Bot responding slowly?**
- This is normal for free tier (cold starts)
- Upgrade to paid deployment for always-on

---

**Your deployment is ready! 🚀**
