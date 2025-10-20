# BETRIX Bot - Project Documentation

### Overview
BETRIX is an AI-powered sports betting Telegram bot designed for a global audience. It offers multi-language support, AI-driven betting tips, a comprehensive gamification system, and a robust affiliate program integrated with **70+ worldwide bookmakers** (including major operators and smaller regional companies). The project aims to provide users with an engaging and rewarding betting experience while generating revenue through affiliate commissions and a premium marketplace. Key capabilities include real-time sports data, personalized AI advice, gamified progression (leaderboards, achievements), an integrated e-commerce store for digital products, and extensive local and cryptocurrency payment options.

### User Preferences
- None recorded yet

### System Architecture
The BETRIX bot is built on a modular architecture separating core functionalities. The **Bot Layer** handles Telegram interactions, while the **AI Service** integrates OpenAI for persona-based responses. A **Sports Service** provides live sports data, and a dedicated **Database** manages user and affiliate information. **Multi-language support** is implemented via a translations module.

The system includes a **Flask-based website** providing a live odds dashboard and JSON API endpoints for real-time data. The core technology stack includes Python 3.11, `python-telegram-bot` for Telegram integration, OpenAI for AI capabilities (using `gpt-4o-mini`), SQLite3 for database management, and APScheduler for task scheduling. The system is designed for global scalability with an async-first approach.

**UI/UX Decisions:**
- Telegram bot interface for primary user interaction.
- Web-based live odds dashboard with responsive HTML/CSS/JS.
- Inline keyboard navigation for the BETRIX Marketplace.
- Gamification elements include live leaderboards, achievement badges, XP levels, and user profiles to enhance engagement.
- Smart notifications for achievement unlocks and level-ups.
- Geo-detection and country-specific filtering for bookmakers and payment methods ensure localized user experience.
- Currency conversion for local pricing in the marketplace.

**Feature Specifications:**
- **AI-Powered Interaction:** Multiple AI personas (Casual, Expert, Meme) for diverse user engagement.
- **Gamification:** Live leaderboards, achievement system (8 badges, 9 XP tiers), live bet tracking, AI transparency dashboard, user profiles, and a points/rewards system.
- **BETRIX Marketplace:** E-commerce store with 7 premium products, shopping cart, integrated checkout supporting 20+ payment methods, and instant digital product delivery.
- **Affiliate System:** Integration with **70+ global bookmakers** (major brands + smaller regional companies), country-specific recommendations, commission optimization (24-40%), and detailed bookmaker information (bonuses, features, payment methods).
- **Payment Integration:** Support for 20+ payment methods including local fiat options (M-Pesa, MTN Mobile Money, PIX, Alipay, WeChat Pay, UPI, OXXO) and 300+ cryptocurrencies. **Direct crypto payments** with unique payment references for each transaction, funds sent directly to configured wallet addresses (BTC: `bc1qt9...`, ETH/ERC-20: `0x8486...`).
- **Crypto Payment System:** Each user receives unique payment instructions with individual Payment IDs, exact crypto amounts, and network details. All payments tracked in database with status monitoring (pending → awaiting_confirmation → confirmed).
- **Real-time Data:** Live sports data and odds from The Odds API.
- **Multi-language Support:** English, Spanish, Portuguese, French.
- **Admin Panel:** Comprehensive tools for monitoring system status, earnings, and processing payouts.

### External Dependencies
- **Telegram Bot API:** For bot communication (`python-telegram-bot`).
- **OpenAI API:** For AI functionalities (`gpt-4o-mini`).
- **The Odds API:** For real-time worldwide sports data (30+ sports, 50+ bookmakers).
- **Stripe:** Payment gateway for global cards, Brazil PIX, China (Alipay, WeChat Pay), India UPI, and Mexico OXXO.
- **Flutterwave:** Payment gateway for African mobile money (M-Pesa, MTN Mobile Money, Airtel Money) and other local African payments.
- **Direct Crypto Payments:** BTC and ETH/ERC-20 payments sent directly to owner's wallets (configured via `CRYPTO_PAYOUT_ADDRESS` and `BTC_PAYOUT_ADDRESS` environment secrets).
- **SQLIte3:** Database for user data, affiliate tracking, and crypto payment records.
- **Flask:** Python web framework for the website and API.
- **APScheduler:** For background task scheduling.

### Recent Changes (October 20, 2025)

**Critical Bug Fixes (Latest):**
- **Fixed BTC Payment Error:** Resolved critical bug preventing all crypto payments (BTC, ETH, USDT, USDC, BNB) from working. Issue was incorrect callback parsing where product IDs containing underscores (like 'vip_tips', 'ai_model') were being split incorrectly. Changed `.split("_", 1)` to `.rsplit("_", 1)` to split from right, preserving product_id while extracting payment_method.
- **Before Fix:** Callback `store_pay_vip_tips_btc` → ['vip', 'tips_btc'] → product_id='vip' (not found) ❌
- **After Fix:** Callback `store_pay_vip_tips_btc` → ['vip_tips', 'btc'] → product_id='vip_tips' (found) ✅
- **Impact:** All crypto payments now work correctly for all 8 store products.

**System Stability Improvements:**
- **Fixed Bot Health Checks:** Resolved false positive health check failures by switching from direct telegram_app import (timing-sensitive) to reliable `/health` endpoint checking. System now reports accurate bot status.
- **Added Favicon:** Created SVG-based favicon route to eliminate 404 errors in browser requests, improving professional appearance.
- **SEO Optimization:** Added `robots.txt` file with proper crawling directives for search engines, disallowing sensitive endpoints (payment callbacks, webhooks, admin).
- **Health Monitoring:** Watchdog system now uses HTTP endpoint for bot status verification instead of module-level imports, eliminating race conditions during initialization.
- **Clean Logs:** System now starts without any health check failures, providing clear operational status.

**Production-Ready Payment System (Latest):**
- **Stripe Webhook Integration:** Added `/stripe-webhook` endpoint handling payment confirmations, session completions, and expirations with automatic database updates and tier upgrades.
- **Comprehensive Payments Table:** New `payments` table tracking all non-crypto transactions (Stripe, Flutterwave) with fields: payment_id, user_id, product_id, tier, amount, payment_method, provider, status, timestamps, metadata.
- **Enhanced Payment UI:** Complete payment method selection with geo-targeted options:
  - Global: Credit/Debit cards (Stripe)
  - Africa (NG, KE, GH, ZA, TZ, UG, RW): Mobile Money (M-Pesa, MTN)
  - Brazil: PIX (instant transfers)
  - Mexico: OXXO (cash payments)
  - India: UPI (PhonePe, Google Pay)
  - China/HK/TW/SG: Alipay
  - Worldwide: BTC, ETH, USDT, USDC, BNB
- **Smart Country Detection:** Automatic local payment method display based on user's country_code, prioritizing regional options while maintaining global fallbacks.
- **Dual Payment Systems:** Parallel tracking for traditional payments (Stripe/Flutterwave) in `payments` table and crypto transactions in `crypto_payments` table.
- **Webhook Security:** Stripe signature verification preventing unauthorized payment confirmations.
- **Automatic Tier Upgrades:** Successful subscription payments automatically update user tier and expiration dates.
- **Payment Status Tracking:** Real-time status updates (pending → completed → expired) with database persistence.
- **Database Methods:** Complete CRUD operations for payment management across both traditional and crypto payment systems.

**Demonstration Odds Data Fallback System:**
- **Honest Labeling:** System now clearly labels data as "demonstration" when The Odds API is unavailable or returns errors, replacing previous misleading "aggregated public sources" claims.
- **User Guidance:** Console logs and documentation guide users to obtain free API key from The Odds API (500 requests/month free tier).
- **Realistic Data Structure:** Demonstration data matches real API response format with realistic odds values, team names, and leagues for development/testing.
- **Smart Fallback Chain:** API → Demonstration Data → Mock Data, with clear messaging at each step.
- **Fixed Success Messages:** System only claims "Using The Odds API" when API actually returns data, preventing misleading logs.
- **Console Messaging:**
  - "📊 Using demonstration odds data (API key required for real-time odds)"
  - "💡 Get free API key: https://the-odds-api.com/ (500 requests/month free)"
  - "💡 Demonstration betting tips (connect real API for live analysis)"
- **Technical Implementation:** Created `OddsScraperService` class providing demonstration data, integrated with `MultiSourceOddsService` for seamless fallback handling.

**Viral Marketing System - Rapid Growth Engine:**
- **Comprehensive Viral System:** Built complete viral marketing infrastructure enabling exponential bot growth through referrals, challenges, and social sharing.
- **Tiered Referral Rewards:** 7-tier bonus system ($5 → $1,200) rewarding users for 1, 3, 5, 10, 25, 50, and 100+ referrals plus 30% lifetime commissions on all referral purchases.
- **Viral Challenges:** Competition system with time-limited challenges ($30-$500 rewards), leaderboards, and automatic participant tracking. 3 active challenges launched.
- **Social Sharing Tools:** 
  - `/share` - Pre-formatted share messages with unique tracking links
  - `/invite` - Multi-campaign invite links (main, challenge, social)
  - Inline sharing via Telegram's switch_inline_query for instant forwarding
- **Viral Commands:**
  - `/share` - Share bot with tiered bonus breakdown and quick share buttons
  - `/invite` - Detailed referral stats, multiple invite links, pro tips
  - `/challenge` - View/join active viral challenges with rewards and leaderboards
  - `/mystats` - Comprehensive viral analytics (personal + platform metrics)
  - `/winners` - Success stories and social proof for credibility
- **Success Story System:** Automated tracking and display of user wins for social proof, featured in `/winners` command.
- **Viral Metrics Tracking:** Complete database tracking of shares, conversions, challenge participation, viral coefficient, and growth rates.
- **Share Templates:** 4 pre-made viral templates (referral invite, win story, achievement share, challenge promotion) optimized for social platforms.
- **Automated Growth Features:**
  - Unique tracking links per campaign
  - Real-time referral stats and tier progress
  - Challenge leaderboards and rankings
  - Platform-wide viral metrics (7-day rolling)
  - Share tracking across all channels

**Major UX Enhancement - Streamlined Navigation:**
- **Enhanced /start Command:** Rich welcome message with 6 quick-access buttons (Live Matches, Get Tips, Store, Bookmakers, Leaderboard, My Profile) for instant navigation from first interaction.
- **New /menu Command:** Central navigation hub with comprehensive button layout for all major features (12 buttons organized by category), displays user tier, provides one-click access to all bot capabilities.
- **Improved /help Command:** Complete command reference with categorized sections (Betting, Gamification, Bookmakers, Store, Settings, Fun, Support) plus quick action buttons for frequently used features.
- **New /trackbet Command:** Manual bet tracking feature allowing users to log their own bets with match info, selection, odds, and stake. Awards 5 XP for each tracked bet, integrates with gamification system.
- **New /wallet Command:** Comprehensive earnings dashboard showing crypto payment history (with status breakdown), affiliate earnings, total referrals, and total commissions. Includes quick links to store and referral program.
- **New /support Command:** Quick support access with multiple contact channels (Telegram, email), common issue guidance, user info display (ID, username) for support tickets.
- **Button-Based Navigation:** All callback handlers fixed to work seamlessly with inline buttons. Users can navigate entire bot via buttons instead of typing commands, improving mobile UX significantly.
- **Unified UX Pattern:** Consistent button layouts across all major commands (start, help, menu, trackbet, wallet, support) with themed icons and clear labeling.

**Previous Updates:**
- **Integrated Secure Crypto Payout System:** Configured two payout wallet addresses as environment secrets:
  - `CRYPTO_PAYOUT_ADDRESS`: For ETH, USDT (ERC-20), USDC (ERC-20), BNB payments
  - `BTC_PAYOUT_ADDRESS`: For Bitcoin payments
- **Individual Payment Links:** Each crypto transaction generates unique Payment ID (format: `BETRIX-{user_id}-{random}`) with specific instructions including exact amount, network, and recipient address.
- **Payment Tracking Database:** Added `crypto_payments` table tracking all transactions with fields: payment_id, user_id, product_id, amounts (USD & crypto), network, payout_address, status, transaction_hash, timestamps.
- **Enhanced User Experience:** Users receive detailed payment instructions in Telegram with step-by-step guides, confirmation buttons, and support links. Payment status updates from pending → awaiting_confirmation → confirmed.
- **Database Methods:** Created `save_crypto_payment()`, `get_crypto_payment()`, and `update_crypto_payment_status()` for complete payment lifecycle management.