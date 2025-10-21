# type: ignore
from flask import Flask, render_template, jsonify, request, redirect
from flask_cors import CORS
import sys
import os
import asyncio
from queue import Queue
from threading import Thread
from telegram import Update
from telegram.ext import Application
import stripe

# Configure timezone to eliminate warnings
os.environ.setdefault('TZ', 'UTC')

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.database import Database
from src.sports_service import SportsDataService
from src.config import BETTING_SITES, TELEGRAM_BOT_TOKEN, VVIP_PRICING, STRIPE_SECRET_KEY, FLUTTERWAVE_SECRET_KEY, PAYMENT_METHODS
from src.bot import BetrixBot
from src.self_healing import self_healing_monitor
from src.watchdog import system_watchdog
from src.payment_service import PaymentService

# Configure Stripe
stripe.api_key = STRIPE_SECRET_KEY

# Initialize payment service
payment_service = PaymentService()

app = Flask(__name__)
CORS(app)

db = Database()
sports = SportsDataService()

# Bot state
bot_instance = None
telegram_app = None
update_queue = Queue()
processing_thread = None

def process_updates():
    """Background thread to process Telegram updates"""
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    
    global bot_instance, telegram_app
    
    async def init_and_process():
        try:
            # Initialize bot
            bot_instance = BetrixBot()
            telegram_app = bot_instance.app
            await telegram_app.initialize()
            print("✅ Telegram bot initialized in webhook mode")
        except Exception as e:
            print(f"❌ Failed to initialize bot: {e}")
            import traceback
            traceback.print_exc()
            return
        
        while True:
            try:
                # Wait for updates from the queue
                update_data = await asyncio.get_event_loop().run_in_executor(
                    None, update_queue.get, True, None
                )
                
                if update_data is None:  # Shutdown signal
                    break
                
                update = Update.de_json(update_data, telegram_app.bot)
                print(f"📥 Processing update: {update.update_id}")
                await telegram_app.process_update(update)
                print(f"✅ Processed update: {update.update_id}")
            except Exception as e:
                print(f"❌ Error processing update: {e}")
                import traceback
                traceback.print_exc()
                
                # Log error to self-healing monitor
                self_healing_monitor.log_error(
                    error_type=type(e).__name__,
                    error_message=str(e),
                    context={"update_id": update.update_id if 'update' in locals() else "unknown"}
                )
    
    try:
        loop.run_until_complete(init_and_process())
    finally:
        loop.close()

def initialize_bot():
    """Start the background bot processing thread - non-blocking"""
    global processing_thread
    if TELEGRAM_BOT_TOKEN and processing_thread is None:
        processing_thread = Thread(target=process_updates, daemon=True)
        processing_thread.start()
        print("🚀 Bot processing thread started (initializing in background)")
    else:
        print("⚠️  Bot not started (token missing or already running)")

def startup_tasks():
    """Run startup tasks in background - NON-BLOCKING"""
    try:
        print("🔄 Starting background tasks...")
        initialize_bot()
        
        # Start watchdog monitoring (optional, can fail gracefully)
        try:
            from src.watchdog import system_watchdog
            system_watchdog.start()
            print("🐕 Watchdog monitoring started")
        except Exception as e:
            print(f"⚠️  Watchdog disabled: {e}")
        
        print("✅ Background tasks initialized")
    except Exception as e:
        print(f"⚠️  Background tasks failed (non-critical): {e}")

@app.route('/')
def index():
    """Root endpoint - optimized for health checks"""
    # Fast response for health check requests (User-Agent contains health check patterns)
    user_agent = request.headers.get('User-Agent', '').lower()
    if 'health' in user_agent or 'check' in user_agent or 'monitor' in user_agent:
        return jsonify({"status": "healthy", "service": "BETRIX"}), 200
    
    # Normal users get the full website
    return render_template('index.html')

@app.route('/robots.txt')
def robots():
    """Serve robots.txt for SEO"""
    from flask import send_from_directory
    return send_from_directory('', 'robots.txt')

@app.route('/favicon.ico')
def favicon():
    """Serve a simple favicon to prevent 404 errors"""
    # Return a simple SVG icon as favicon
    svg_icon = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">
        <rect width="100" height="100" rx="15" fill="#667eea"/>
        <text x="50" y="70" font-size="60" font-weight="bold" fill="white" text-anchor="middle" font-family="Arial">B</text>
    </svg>'''
    from flask import Response
    return Response(svg_icon, mimetype='image/svg+xml')

@app.route('/health')
def health():
    """Lightweight health check for deployment - returns immediately"""
    return jsonify({
        "status": "healthy",
        "service": "BETRIX",
        "timestamp": __import__('datetime').datetime.now().isoformat()
    }), 200

@app.route('/health/detailed')
def health_detailed():
    """Enhanced health check with full system status"""
    health_report = self_healing_monitor.get_health_report()
    health_report["service"] = "BETRIX"
    health_report["bot_initialized"] = telegram_app is not None
    return jsonify(health_report), 200

@app.route('/api/diagnostics')
def diagnostics():
    """AI-powered error analytics and system diagnostics"""
    analytics = self_healing_monitor.get_error_analytics()
    return jsonify({
        "success": True,
        "data": analytics
    })

@app.route('/api/error-logs')
def error_logs():
    """Recent error logs with AI insights"""
    recent_errors = list(self_healing_monitor.error_history)[-20:]
    return jsonify({
        "success": True,
        "data": {
            "errors": recent_errors,
            "total_logged": len(self_healing_monitor.error_history),
            "auto_fixes_available": len(self_healing_monitor.recovery_actions)
        }
    })

@app.route('/api/watchdog-status')
def watchdog_status():
    """System watchdog monitoring status"""
    status = system_watchdog.get_status()
    return jsonify({
        "success": True,
        "data": status
    })

@app.route('/subscribe')
def subscribe_page():
    """Subscription payment page"""
    tier = request.args.get('tier', 'premium')
    user_id = request.args.get('user_id')
    
    if tier not in VVIP_PRICING or tier == 'basic':
        return "Invalid subscription tier", 400
    
    tier_info = VVIP_PRICING[tier]
    
    html = f'''<!DOCTYPE html>
    <html><head><title>Subscribe to {tier_info["name"]}</title>
    <style>body{{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif;background:linear-gradient(135deg,#667eea 0%,#764ba2 100%);padding:20px;margin:0}}.container{{max-width:500px;margin:50px auto;background:white;padding:40px;border-radius:15px;box-shadow:0 10px 40px rgba(0,0,0,0.3)}}h1{{color:#333;margin-top:0}}.price{{font-size:48px;font-weight:bold;color:#667eea;margin:20px 0}}.subscribe-btn{{width:100%;padding:15px;background:#667eea;color:white;border:none;border-radius:8px;font-size:18px;font-weight:bold;cursor:pointer;margin-top:20px}}</style></head>
    <body><div class="container"><h1>💎 {tier_info["name"]}</h1><div class="price">${tier_info["price"]}/month</div>
    <form action="/create-checkout-session" method="POST"><input type="hidden" name="tier" value="{tier}"><input type="hidden" name="user_id" value="{user_id}">
    <button type="submit" class="subscribe-btn">💳 Subscribe Now with Stripe</button></form>
    <p style="text-align:center;color:#666;margin-top:20px">✨ Secure payment · 🔄 Cancel anytime</p></div></body></html>'''
    return html

@app.route('/create-checkout-session', methods=['POST'])
def create_checkout_session():
    """Create Stripe checkout session"""
    tier = request.form.get('tier')
    user_id = request.form.get('user_id')
    
    if not STRIPE_SECRET_KEY:
        return "Stripe not configured. Contact support to set up payments.", 503
    
    if tier not in VVIP_PRICING or tier == 'basic':
        return "Invalid tier", 400
    
    tier_info = VVIP_PRICING[tier]
    domain = os.getenv('REPLIT_DEV_DOMAIN', 'localhost:5000')
    
    try:
        checkout_session = stripe.checkout.Session.create(
            payment_method_types=['card'],
            line_items=[{
                'price_data': {
                    'currency': 'usd',
                    'unit_amount': int(tier_info['price'] * 100),
                    'product_data': {
                        'name': f'BETRIX {tier_info["name"]}',
                        'description': f'Monthly subscription',
                    },
                    'recurring': {'interval': 'month'},
                },
                'quantity': 1,
            }],
            mode='subscription',
            success_url=f'https://{domain}/payment-success?tier={tier}&user_id={user_id}',
            cancel_url=f'https://{domain}/payment-cancel',
            metadata={'tier': tier, 'user_id': user_id}
        )
        return redirect(checkout_session.url, code=303)
    except Exception as e:
        return f"Payment error: {str(e)}", 500

@app.route('/payment-success')
def payment_success():
    """Payment success page - DISPLAY ONLY, NO FULFILLMENT
    
    SECURITY NOTE: This page does NOT process payments or upgrade users.
    All fulfillment happens in the verified webhook handler to prevent fraud.
    """
    tier = request.args.get('tier', 'premium')
    tier_name = VVIP_PRICING.get(tier, {}).get('name', 'Premium')
    
    return f'''
    <html>
    <head>
        <meta charset="UTF-8">
        <title>Payment Successful - BETRIX</title>
    </head>
    <body style="font-family:sans-serif;text-align:center;padding:50px;background:linear-gradient(135deg,#667eea 0%,#764ba2 100%);">
        <div style="background:white;padding:50px;border-radius:15px;max-width:500px;margin:auto;">
            <div style="font-size:80px">🎉</div>
            <h1>Payment Successful!</h1>
            <p>Your {tier_name} subscription is being activated.</p>
            <p>You'll receive confirmation in the bot within a few moments.</p>
            <p><strong>You can now return to Telegram and type /profile to check your status.</strong></p>
            <div style="margin-top: 30px; padding: 15px; background: #f0f0f0; border-radius: 10px;">
                <small>⏳ Activation typically takes 5-30 seconds</small>
            </div>
        </div>
    </body>
    </html>
    '''

@app.route('/payment-cancel')
def payment_cancel():
    return '<html><body style="font-family:sans-serif;text-align:center;padding:50px;"><h1>Payment Cancelled</h1><p>No charges were made. Return to the bot and use /subscribe to try again.</p></body></html>'

@app.route('/payment-select')
def payment_select():
    """Payment method selection and routing"""
    tier = request.args.get('tier', 'premium')
    user_id = request.args.get('user_id')
    method = request.args.get('method', 'stripe_card')
    country = request.args.get('country', 'US')
    
    if not user_id or tier not in VVIP_PRICING:
        return "Invalid request", 400
    
    tier_info = VVIP_PRICING[tier]
    
    # Route to appropriate payment provider
    if method.startswith('flutterwave_'):
        return redirect(f"/payment-flutterwave?tier={tier}&user_id={user_id}&method={method}&country={country}")
    elif method.startswith('stripe_'):
        return redirect(f"/payment-stripe?tier={tier}&user_id={user_id}&method={method}&country={country}")
    elif method.startswith('crypto_'):
        return redirect(f"/payment-crypto?tier={tier}&user_id={user_id}&method={method}")
    else:
        return "Payment method not supported", 400

@app.route('/payment-flutterwave')
def payment_flutterwave():
    """Flutterwave payment page"""
    tier = request.args.get('tier', 'premium')
    user_id = request.args.get('user_id')
    method = request.args.get('method', 'flutterwave_card')
    country = request.args.get('country', 'NG')
    
    if not FLUTTERWAVE_SECRET_KEY:
        return "Flutterwave not configured. Contact support.", 503
    
    tier_info = VVIP_PRICING.get(tier)
    if not tier_info:
        return "Invalid tier", 400
    
    # Get user data
    try:
        user_data = db.get_user(int(user_id))
        email = user_data.get('username', f'user{user_id}') + '@telegram.user' if user_data else f'user{user_id}@telegram.user'
    except:
        email = f'user{user_id}@telegram.user'
    
    # Get local currency and price
    currency = payment_service.get_payment_currencies(country)
    usd_price = tier_info['price']
    local_price = payment_service.convert_to_local_currency(usd_price, currency)
    
    # Create Flutterwave payment
    payment_result = payment_service.create_flutterwave_payment(
        user_id=user_id,
        amount=local_price,
        currency=currency,
        email=email,
        phone_number=None,
        payment_method=method,
        tier=tier
    )
    
    if payment_result.get('success'):
        return redirect(payment_result['payment_url'])
    else:
        return f"Payment error: {payment_result.get('error')}", 500

@app.route('/payment-stripe')
def payment_stripe():
    """Stripe payment with local methods (PIX, Alipay, etc.)"""
    tier = request.args.get('tier', 'premium')
    user_id = request.args.get('user_id')
    method = request.args.get('method', 'stripe_card')
    country = request.args.get('country', 'US')
    
    if not STRIPE_SECRET_KEY:
        return "Stripe not configured. Contact support.", 503
    
    tier_info = VVIP_PRICING.get(tier)
    if not tier_info:
        return "Invalid tier", 400
    
    # Map method to Stripe payment method type
    payment_method_types = {
        'stripe_card': ['card'],
        'stripe_pix': ['pix'],
        'stripe_alipay': ['alipay'],
        'stripe_wechat': ['wechat_pay'],
        'stripe_oxxo': ['oxxo'],
        'stripe_upi': ['upi']
    }
    
    method_types = payment_method_types.get(method, ['card'])
    
    # Get local price
    currency = payment_service.get_payment_currencies(country)
    usd_price = tier_info['price']
    local_price = payment_service.convert_to_local_currency(usd_price, currency)
    
    domain = os.getenv('REPLIT_DEV_DOMAIN', 'localhost:5000')
    
    try:
        checkout_session = stripe.checkout.Session.create(
            payment_method_types=method_types,
            line_items=[{
                'price_data': {
                    'currency': currency.lower(),
                    'unit_amount': int(local_price * 100),
                    'product_data': {
                        'name': f'BETRIX {tier_info["name"]}',
                        'description': 'Monthly subscription',
                    },
                    'recurring': {'interval': 'month'},
                },
                'quantity': 1,
            }],
            mode='subscription',
            success_url=f'https://{domain}/payment-success?tier={tier}&user_id={user_id}',
            cancel_url=f'https://{domain}/payment-cancel',
            metadata={'tier': tier, 'user_id': user_id, 'country': country}
        )
        return redirect(checkout_session.url, code=303)
    except Exception as e:
        return f"Payment error: {str(e)}", 500

@app.route('/payment-callback')
def payment_callback():
    """Flutterwave payment callback"""
    status = request.args.get('status')
    tx_ref = request.args.get('tx_ref')
    transaction_id = request.args.get('transaction_id')
    
    if status == 'successful' and transaction_id:
        # Verify payment
        verification = payment_service.verify_flutterwave_payment(transaction_id)
        
        if verification.get('verified'):
            # Extract metadata
            meta = verification.get('meta', {})
            user_id = meta.get('user_id')
            tier = meta.get('tier')
            
            # Upgrade user
            if user_id and tier:
                try:
                    db.update_user_settings(int(user_id), tier=tier)
                    tier_name = VVIP_PRICING.get(tier, {}).get('name', 'Premium')
                    return f'<html><body style="font-family:sans-serif;text-align:center;padding:50px;background:linear-gradient(135deg,#667eea 0%,#764ba2 100%);"><div style="background:white;padding:50px;border-radius:15px;max-width:500px;margin:auto;"><div style="font-size:80px">🎉</div><h1>Welcome to {tier_name}!</h1><p>Payment successful! Your subscription is now active.</p><p>Return to Telegram and type /settings to see your new tier.</p></div></body></html>'
                except Exception as e:
                    print(f"Error upgrading user: {e}")
            
            return '<html><body style="text-align:center;padding:50px;"><h1>Payment Successful!</h1><p>Return to the bot</p></body></html>'
        else:
            return '<html><body style="text-align:center;padding:50px;"><h1>Payment Verification Failed</h1><p>Please contact support</p></body></html>'
    elif status == 'cancelled':
        return redirect('/payment-cancel')
    else:
        return '<html><body style="text-align:center;padding:50px;"><h1>Payment Failed</h1><p>Return to the bot and try again</p></body></html>'

@app.route('/payment-crypto')
def payment_crypto():
    """Cryptocurrency payment with NOWPayments"""
    tier = request.args.get('tier', 'premium')
    user_id = request.args.get('user_id')
    method = request.args.get('method', 'crypto_btc')
    
    tier_info = VVIP_PRICING.get(tier)
    if not tier_info or not user_id:
        return "Invalid request", 400
    
    # Create crypto payment with NOWPayments
    payment_result = payment_service.create_nowpayments_payment(
        user_id=user_id,
        amount_usd=tier_info['price'],
        crypto_currency=method,
        tier=tier
    )
    
    if payment_result.get('success'):
        # Redirect to custom crypto payment page
        payment_id = payment_result['payment_id']
        return redirect(f"/crypto-payment/{payment_id}?tier={tier}&user_id={user_id}")
    else:
        return f"Payment error: {payment_result.get('error')}", 500

@app.route('/crypto-payment/<payment_id>')
def crypto_payment_page(payment_id):
    """Custom cryptocurrency payment page"""
    tier = request.args.get('tier', 'premium')
    user_id = request.args.get('user_id')
    
    # Get payment details from NOWPayments
    payment_details = payment_service.verify_nowpayments_payment(payment_id)
    
    if not payment_details:
        return "Payment not found", 404
    
    tier_info = VVIP_PRICING.get(tier, {})
    
    # Beautiful crypto payment page
    return f'''
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Crypto Payment - BETRIX</title>
        <style>
            body {{
                font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                padding: 20px;
                margin: 0;
            }}
            .container {{
                max-width: 600px;
                margin: 0 auto;
                background: white;
                border-radius: 20px;
                padding: 40px;
                box-shadow: 0 20px 60px rgba(0,0,0,0.3);
            }}
            h1 {{ color: #333; margin-bottom: 10px; }}
            .tier {{ color: #667eea; font-size: 24px; font-weight: bold; margin-bottom: 30px; }}
            .payment-box {{
                background: #f8f9fa;
                border-radius: 10px;
                padding: 20px;
                margin: 20px 0;
                border-left: 4px solid #667eea;
            }}
            .qr-code {{
                text-align: center;
                margin: 30px 0;
                padding: 20px;
                background: white;
                border-radius: 10px;
            }}
            .address {{
                background: #fff;
                padding: 15px;
                border-radius: 8px;
                word-break: break-all;
                font-family: 'Courier New', monospace;
                border: 2px dashed #667eea;
                margin: 15px 0;
            }}
            .copy-btn {{
                background: #667eea;
                color: white;
                border: none;
                padding: 12px 30px;
                border-radius: 25px;
                cursor: pointer;
                font-size: 16px;
                margin-top: 10px;
            }}
            .copy-btn:hover {{ background: #5568d3; }}
            .amount {{ font-size: 32px; font-weight: bold; color: #667eea; }}
            .status {{
                text-align: center;
                padding: 15px;
                background: #fff3cd;
                border-radius: 10px;
                margin: 20px 0;
                border-left: 4px solid #ffc107;
            }}
            .instructions {{
                background: #e7f3ff;
                padding: 20px;
                border-radius: 10px;
                margin: 20px 0;
            }}
            .step {{ margin: 10px 0; padding-left: 25px; position: relative; }}
            .step:before {{
                content: "✓";
                position: absolute;
                left: 0;
                color: #667eea;
                font-weight: bold;
            }}
        </style>
        <script>
            function copyAddress() {{
                const address = document.getElementById('address').innerText;
                navigator.clipboard.writeText(address).then(() => {{
                    const btn = document.getElementById('copyBtn');
                    btn.innerText = '✓ Copied!';
                    setTimeout(() => {{ btn.innerText = 'Copy Address'; }}, 2000);
                }});
            }}
            
            // Auto-refresh to check payment status
            setTimeout(() => {{
                window.location.href = '/crypto-payment-status/{payment_id}?tier={tier}&user_id={user_id}';
            }}, 60000);  // Check after 1 minute
        </script>
    </head>
    <body>
        <div class="container">
            <h1>🔐 Complete Your Payment</h1>
            <div class="tier">BETRIX {tier_info.get('name', 'Premium')}</div>
            
            <div class="status">
                <strong>⏳ Waiting for payment...</strong><br>
                Payment ID: {payment_id}
            </div>
            
            <div class="payment-box">
                <h3>Amount to Pay</h3>
                <div class="amount">{payment_details.get('pay_amount', 'Loading...')} {payment_details.get('pay_currency', '').upper()}</div>
                <small>≈ ${tier_info.get('price', 29.99)} USD</small>
            </div>
            
            <div class="qr-code">
                <img src="https://api.qrserver.com/v1/create-qr-code/?size=200x200&data={payment_details.get('pay_address', '')}" alt="QR Code">
                <p><small>Scan with your crypto wallet</small></p>
            </div>
            
            <div class="payment-box">
                <h3>Payment Address</h3>
                <div class="address" id="address">{payment_details.get('pay_address', 'Loading...')}</div>
                <button class="copy-btn" id="copyBtn" onclick="copyAddress()">Copy Address</button>
            </div>
            
            <div class="instructions">
                <h3>📝 How to Pay</h3>
                <div class="step">Open your crypto wallet (Trust Wallet, MetaMask, Binance, etc.)</div>
                <div class="step">Select {payment_details.get('pay_currency', 'BTC').upper()} and send exactly the amount shown above</div>
                <div class="step">Send to the address above (or scan the QR code)</div>
                <div class="step">Wait for confirmation (usually 10-30 minutes)</div>
                <div class="step">Your subscription will activate automatically!</div>
            </div>
            
            <p style="text-align:center; color: #666; margin-top: 30px;">
                ✨ This page will auto-refresh to check payment status<br>
                💡 Keep this page open until payment is confirmed
            </p>
        </div>
    </body>
    </html>
    '''

@app.route('/crypto-payment-status/<payment_id>')
def crypto_payment_status(payment_id):
    """Check crypto payment status - DISPLAY ONLY
    
    SECURITY NOTE: User upgrades happen in the verified webhook handler,
    not in this publicly accessible status page.
    """
    tier = request.args.get('tier', 'premium')
    user_id = request.args.get('user_id')
    
    # Check payment status (read-only, no fulfillment)
    verification = payment_service.verify_nowpayments_payment(payment_id)
    
    if verification.get('verified'):
        # Payment confirmed! Show success (webhook handles fulfillment)
        return redirect(f'/payment-success?tier={tier}')
    else:
        # Still waiting - show status page
        status = verification.get('status', 'waiting')
        status_messages = {
            'waiting': '⏳ Waiting for payment...',
            'confirming': '🔄 Confirming your transaction...',
            'sending': '📤 Processing payment...',
            'partially_paid': '⚠️ Partial payment received - please complete payment',
            'failed': '❌ Payment failed - please try again',
            'expired': '⏰ Payment expired - please create a new payment'
        }
        
        message = status_messages.get(status, '⏳ Processing...')
        
        return f'''
        <!DOCTYPE html>
        <html>
        <head>
            <meta charset="UTF-8">
            <meta http-equiv="refresh" content="30">
            <title>Payment Status - BETRIX</title>
            <style>
                body {{
                    font-family: sans-serif;
                    text-align: center;
                    padding: 50px;
                    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                }}
                .container {{
                    background: white;
                    padding: 50px;
                    border-radius: 15px;
                    max-width: 500px;
                    margin: auto;
                }}
                .spinner {{
                    border: 4px solid #f3f3f3;
                    border-top: 4px solid #667eea;
                    border-radius: 50%;
                    width: 60px;
                    height: 60px;
                    animation: spin 1s linear infinite;
                    margin: 20px auto;
                }}
                @keyframes spin {{ 0% {{ transform: rotate(0deg); }} 100% {{ transform: rotate(360deg); }} }}
            </style>
        </head>
        <body>
            <div class="container">
                <div class="spinner"></div>
                <h1>{message}</h1>
                <p>Payment ID: {payment_id}</p>
                <p><small>This page auto-refreshes every 30 seconds</small></p>
                <p><a href="/crypto-payment/{payment_id}?tier={tier}&user_id={user_id}">Return to payment page</a></p>
            </div>
        </body>
        </html>
        '''

@app.route('/crypto-webhook', methods=['POST'])
def crypto_webhook():
    """NOWPayments IPN webhook handler"""
    import hmac
    import hashlib
    import json
    
    # Get the signature from header
    signature = request.headers.get('x-nowpayments-sig')
    ipn_secret = payment_service.nowpayments_ipn_secret
    
    if not ipn_secret:
        print("⚠️ NOWPayments IPN secret not configured")
        return jsonify({"error": "IPN secret not configured"}), 500
    
    # Get the raw body
    body = request.get_json()
    
    # Verify signature
    sorted_body = json.dumps(body, separators=(',', ':'), sort_keys=True)
    expected_signature = hmac.new(
        ipn_secret.encode('utf-8'),
        sorted_body.encode('utf-8'),
        hashlib.sha512
    ).hexdigest()
    
    if signature != expected_signature:
        print("⚠️ Invalid NOWPayments signature")
        return jsonify({"error": "Invalid signature"}), 403
    
    # Process the payment notification
    payment_status = body.get('payment_status')
    order_id = body.get('order_id')
    payment_id = body.get('payment_id')
    
    print(f"💰 Crypto payment update: {payment_id} - {payment_status}")
    
    if payment_status in ['finished', 'confirmed']:
        # Extract user_id and tier from order_id
        # Format: betrix-{tier}-{user_id}-{uuid}
        try:
            parts = order_id.split('-')
            if len(parts) >= 3:
                tier = parts[1]
                user_id = parts[2]
                
                # Upgrade user
                db.update_user_settings(int(user_id), tier=tier)
                print(f"✅ User {user_id} upgraded to {tier} via crypto payment")
        except Exception as e:
            print(f"Error processing crypto webhook: {e}")
    
    return jsonify({"status": "ok"}), 200

@app.route('/stripe-webhook', methods=['POST'])
def stripe_webhook():
    """Handle Stripe payment webhooks for payment confirmations"""
    payload = request.get_data()
    sig_header = request.headers.get('Stripe-Signature')
    
    try:
        # Verify webhook signature
        event = stripe.Webhook.construct_event(
            payload, sig_header, os.getenv('STRIPE_WEBHOOK_SECRET', '')
        )
    except ValueError:
        return jsonify({"error": "Invalid payload"}), 400
    except stripe.error.SignatureVerificationError:
        return jsonify({"error": "Invalid signature"}), 400
    
    # Handle the event
    if event['type'] == 'checkout.session.completed':
        session = event['data']['object']
        
        # Extract order details from metadata
        user_id = session.get('metadata', {}).get('user_id')
        product_id = session.get('metadata', {}).get('product_id')
        tier = session.get('metadata', {}).get('tier')
        amount = session.get('amount_total', 0) / 100  # Convert from cents
        
        # Save successful payment to database
        payment_id = session.get('id')
        db.execute("""
            INSERT OR REPLACE INTO payments (
                payment_id, user_id, product_id, tier, amount_usd,
                payment_method, status, created_at, completed_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (payment_id, user_id, product_id, tier, amount, 
              'stripe_card', 'completed', 
              datetime.now().isoformat(), 
              datetime.now().isoformat()))
        
        # Update user subscription if this was a tier upgrade
        if tier and tier in ['premium', 'vvip']:
            db.execute("""
                UPDATE users SET tier = ?, tier_expires = datetime('now', '+30 days')
                WHERE user_id = ?
            """, (tier, user_id))
        
        print(f"✅ Payment confirmed: {payment_id} for user {user_id}")
        
        # TODO: Send notification to user via Telegram
        # This would require async handling or a background task
    
    elif event['type'] == 'checkout.session.expired':
        session = event['data']['object']
        payment_id = session.get('id')
        
        db.execute("""
            UPDATE payments SET status = 'expired'
            WHERE payment_id = ?
        """, (payment_id,))
        
        print(f"⏰ Payment expired: {payment_id}")
    
    return jsonify({"status": "success"}), 200

@app.route('/telegram-webhook', methods=['POST'])
def telegram_webhook():
    """Non-blocking webhook handler - queues updates for background processing"""
    try:
        json_data = request.get_json(force=True)
        
        # Queue the update even if bot isn't ready yet
        # The processing thread will handle it once initialized
        update_queue.put(json_data)
        
        if not telegram_app:
            print("⚠️  Webhook received update before bot fully initialized - queued for processing")
        
        # Always return OK to Telegram (updates are queued)
        return jsonify({"status": "ok"}), 200
    except Exception as e:
        print(f"❌ Error receiving webhook: {e}")
        import traceback
        traceback.print_exc()
        return jsonify({"error": str(e)}), 500

@app.route('/api/live-matches')
def get_live_matches():
    matches = sports.get_live_matches()
    return jsonify({"success": True, "data": matches})

@app.route('/api/upcoming-matches')
def get_upcoming_matches():
    matches = sports.get_upcoming_matches()
    return jsonify({"success": True, "data": matches})

@app.route('/api/betting-tips')
def get_betting_tips():
    tips = sports.get_betting_tips()
    return jsonify({"success": True, "data": tips})

@app.route('/api/affiliate-links')
def get_affiliate_links():
    return jsonify({"success": True, "data": BETTING_SITES})

@app.route('/api/stats')
def get_platform_stats():
    conn = db.get_connection()
    total_users = conn.execute("SELECT COUNT(*) FROM users").fetchone()[0]
    total_bets = conn.execute("SELECT COUNT(*) FROM betting_history").fetchone()[0]
    total_referrals = conn.execute("SELECT COUNT(*) FROM referrals").fetchone()[0]
    conn.close()
    
    return jsonify({
        "success": True,
        "data": {
            "total_users": total_users,
            "total_bets": total_bets,
            "total_referrals": total_referrals
        }
    })

# Initialize background tasks on first request (lazy initialization)
_background_initialized = False

@app.before_request
def lazy_init():
    """Initialize background tasks on first request - non-blocking"""
    global _background_initialized
    if not _background_initialized and TELEGRAM_BOT_TOKEN:
        _background_initialized = True
        # Start in background thread - doesn't block request
        Thread(target=startup_tasks, daemon=True).start()

if __name__ == '__main__':
    print("🌐 BETRIX Website starting...")
    print("📊 Live odds dashboard available at http://0.0.0.0:5000")
    print("⏳ Bot and watchdog will initialize in background...")
    
    deployment_mode = os.getenv('REPL_DEPLOYMENT', 'false').lower() == 'true'
    
    if deployment_mode:
        print("🚀 Running in DEPLOYMENT mode (webhook)")
        app.run(host='0.0.0.0', port=5000, debug=False)
    else:
        print("🔧 Running in DEVELOPMENT mode (webhook)")
        # Disable Flask reloader to prevent event loop issues
        app.run(host='0.0.0.0', port=5000, debug=False, use_reloader=False)
