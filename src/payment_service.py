import os
import requests
import uuid
from datetime import datetime

class PaymentService:
    """Multi-provider payment service supporting Stripe, Flutterwave, and local methods"""
    
    def __init__(self):
        self.flutterwave_secret = os.getenv("FLUTTERWAVE_SECRET_KEY", "")
        self.stripe_secret = os.getenv("STRIPE_SECRET_KEY", "")
        self.nowpayments_api_key = os.getenv("NOWPAYMENTS_API_KEY", "")
        self.nowpayments_ipn_secret = os.getenv("NOWPAYMENTS_IPN_SECRET", "")
        
        # Load payout addresses
        self.crypto_payout_address = os.getenv("CRYPTO_PAYOUT_ADDRESS", "")
        self.btc_payout_address = os.getenv("BTC_PAYOUT_ADDRESS", "")
        
    def get_available_methods(self, country_code):
        """Get available payment methods for a user's country"""
        methods = []
        
        if country_code in ['NG', 'GH', 'KE', 'ZA', 'TZ', 'UG', 'RW']:
            methods.extend([
                {
                    'id': 'flutterwave_mobile_money',
                    'name': 'Mobile Money (M-Pesa, MTN)',
                    'description': 'Pay with your mobile money account',
                    'provider': 'flutterwave',
                    'icon': '📱',
                    'countries': ['KE', 'UG', 'TZ', 'RW', 'GH', 'NG', 'ZA']
                },
                {
                    'id': 'flutterwave_card',
                    'name': 'Card (Visa, Mastercard)',
                    'description': 'Pay with debit/credit card',
                    'provider': 'flutterwave',
                    'icon': '💳',
                    'countries': ['NG', 'GH', 'KE', 'ZA', 'TZ', 'UG', 'RW']
                },
                {
                    'id': 'flutterwave_bank',
                    'name': 'Bank Transfer',
                    'description': 'Direct bank transfer',
                    'provider': 'flutterwave',
                    'icon': '🏦',
                    'countries': ['NG', 'GH', 'KE', 'ZA']
                }
            ])
        
        if country_code == 'BR':
            methods.extend([
                {
                    'id': 'stripe_pix',
                    'name': 'PIX',
                    'description': 'Instant bank transfer (Brazil)',
                    'provider': 'stripe',
                    'icon': '🇧🇷',
                    'countries': ['BR']
                }
            ])
        
        if country_code in ['MX', 'AR', 'CL', 'CO', 'PE']:
            methods.extend([
                {
                    'id': 'stripe_card',
                    'name': 'Credit/Debit Card',
                    'description': 'Visa, Mastercard, local cards',
                    'provider': 'stripe',
                    'icon': '💳',
                    'countries': ['MX', 'AR', 'CL', 'CO', 'PE']
                }
            ])
            
        if country_code == 'MX':
            methods.append({
                'id': 'stripe_oxxo',
                'name': 'OXXO',
                'description': 'Pay cash at OXXO stores',
                'provider': 'stripe',
                'icon': '🏪',
                'countries': ['MX']
            })
        
        if country_code in ['CN', 'HK', 'TW', 'SG']:
            methods.extend([
                {
                    'id': 'stripe_alipay',
                    'name': 'Alipay',
                    'description': 'Pay with Alipay wallet',
                    'provider': 'stripe',
                    'icon': '🇨🇳',
                    'countries': ['CN', 'HK', 'TW', 'SG']
                },
                {
                    'id': 'stripe_wechat',
                    'name': 'WeChat Pay',
                    'description': 'Pay with WeChat',
                    'provider': 'stripe',
                    'icon': '💬',
                    'countries': ['CN', 'HK']
                }
            ])
        
        if country_code in ['IN']:
            methods.extend([
                {
                    'id': 'stripe_upi',
                    'name': 'UPI',
                    'description': 'PhonePe, Google Pay, Paytm',
                    'provider': 'stripe',
                    'icon': '🇮🇳',
                    'countries': ['IN']
                }
            ])
        
        if self.stripe_secret:
            methods.append({
                'id': 'stripe_card',
                'name': 'Credit/Debit Card (Global)',
                'description': 'Visa, Mastercard, Amex',
                'provider': 'stripe',
                'icon': '💳',
                'countries': ['ALL']
            })
        
        # Add cryptocurrency payment options (available globally)
        if self.nowpayments_api_key:
            methods.extend([
                {
                    'id': 'crypto_btc',
                    'name': 'Bitcoin (BTC)',
                    'description': 'Pay with Bitcoin',
                    'provider': 'nowpayments',
                    'icon': '₿',
                    'countries': ['ALL']
                },
                {
                    'id': 'crypto_eth',
                    'name': 'Ethereum (ETH)',
                    'description': 'Pay with Ethereum',
                    'provider': 'nowpayments',
                    'icon': 'Ξ',
                    'countries': ['ALL']
                },
                {
                    'id': 'crypto_usdt',
                    'name': 'USDT (Tether)',
                    'description': 'Pay with stablecoin USDT',
                    'provider': 'nowpayments',
                    'icon': '₮',
                    'countries': ['ALL']
                },
                {
                    'id': 'crypto_usdc',
                    'name': 'USDC',
                    'description': 'Pay with stablecoin USDC',
                    'provider': 'nowpayments',
                    'icon': '💵',
                    'countries': ['ALL']
                },
                {
                    'id': 'crypto_bnb',
                    'name': 'BNB (Binance Coin)',
                    'description': 'Pay with BNB',
                    'provider': 'nowpayments',
                    'icon': '🔶',
                    'countries': ['ALL']
                }
            ])
        
        return methods
    
    def create_flutterwave_payment(self, user_id, amount, currency, email, phone_number, payment_method, tier):
        """Create Flutterwave payment link"""
        if not self.flutterwave_secret:
            return {'error': 'Flutterwave not configured'}
        
        tx_ref = f"betrix-{tier}-{user_id}-{uuid.uuid4()}"
        
        domain = os.getenv('REPLIT_DEV_DOMAIN', 'localhost:5000')
        
        payload = {
            "tx_ref": tx_ref,
            "amount": amount,
            "currency": currency,
            "redirect_url": f"https://{domain}/payment-callback",
            "customer": {
                "email": email,
                "phonenumber": phone_number or "",
                "name": f"User {user_id}"
            },
            "customizations": {
                "title": f"BETRIX {tier.upper()} Subscription",
                "description": f"Monthly subscription to BETRIX {tier}",
                "logo": "https://your-logo-url.com/logo.png"
            },
            "payment_options": self._get_flw_payment_option(payment_method),
            "meta": {
                "user_id": user_id,
                "tier": tier,
                "subscription": "true"
            }
        }
        
        headers = {
            "Authorization": f"Bearer {self.flutterwave_secret}",
            "Content-Type": "application/json"
        }
        
        try:
            response = requests.post(
                "https://api.flutterwave.com/v3/payments",
                json=payload,
                headers=headers
            )
            result = response.json()
            
            if result.get('status') == 'success':
                return {
                    'success': True,
                    'payment_url': result['data']['link'],
                    'tx_ref': tx_ref
                }
            else:
                return {'error': result.get('message', 'Payment creation failed')}
        except Exception as e:
            return {'error': str(e)}
    
    def _get_flw_payment_option(self, payment_method):
        """Map payment method to Flutterwave payment options"""
        mapping = {
            'flutterwave_mobile_money': 'mobilemoney',
            'flutterwave_card': 'card',
            'flutterwave_bank': 'banktransfer',
            'flutterwave_ussd': 'ussd'
        }
        return mapping.get(payment_method, 'card')
    
    def verify_flutterwave_payment(self, transaction_id):
        """Verify Flutterwave payment status"""
        if not self.flutterwave_secret:
            return {'verified': False, 'error': 'Flutterwave not configured'}
        
        headers = {
            "Authorization": f"Bearer {self.flutterwave_secret}"
        }
        
        try:
            response = requests.get(
                f"https://api.flutterwave.com/v3/transactions/{transaction_id}/verify",
                headers=headers
            )
            result = response.json()
            
            if result.get('status') == 'success' and result['data']['status'] == 'successful':
                return {
                    'verified': True,
                    'amount': result['data']['amount'],
                    'currency': result['data']['currency'],
                    'customer_email': result['data']['customer']['email'],
                    'tx_ref': result['data']['tx_ref'],
                    'meta': result['data'].get('meta', {})
                }
            else:
                return {'verified': False, 'status': result['data'].get('status')}
        except Exception as e:
            return {'verified': False, 'error': str(e)}
    
    def get_payment_currencies(self, country_code):
        """Get supported currencies for a country"""
        currency_map = {
            'NG': 'NGN', 'GH': 'GHS', 'KE': 'KES', 'ZA': 'ZAR',
            'TZ': 'TZS', 'UG': 'UGX', 'RW': 'RWF',
            'BR': 'BRL', 'MX': 'MXN', 'AR': 'ARS', 'CL': 'CLP',
            'CO': 'COP', 'PE': 'PEN',
            'CN': 'CNY', 'IN': 'INR', 'SG': 'SGD'
        }
        return currency_map.get(country_code, 'USD')
    
    def convert_to_local_currency(self, usd_amount, target_currency):
        """Convert USD to local currency (simplified rates)"""
        rates = {
            'NGN': 1500, 'GHS': 14, 'KES': 150, 'ZAR': 18,
            'TZS': 2500, 'UGX': 3700, 'RWF': 1300,
            'BRL': 5, 'MXN': 17, 'ARS': 850, 'CLP': 950,
            'COP': 4000, 'PEN': 3.7,
            'CNY': 7, 'INR': 83, 'SGD': 1.3,
            'USD': 1
        }
        return round(usd_amount * rates.get(target_currency, 1), 2)
    
    def create_direct_crypto_payment(self, user_id, amount_usd, crypto_currency, tier_or_product):
        """Create direct crypto payment with user's payout address"""
        
        # Map payment method ID to crypto currency and address
        crypto_map = {
            'crypto_btc': {'code': 'BTC', 'network': 'Bitcoin', 'decimals': 8},
            'crypto_eth': {'code': 'ETH', 'network': 'Ethereum', 'decimals': 4},
            'crypto_usdt': {'code': 'USDT', 'network': 'ERC-20', 'decimals': 2},
            'crypto_usdc': {'code': 'USDC', 'network': 'ERC-20', 'decimals': 2},
            'crypto_bnb': {'code': 'BNB', 'network': 'BSC', 'decimals': 4}
        }
        
        crypto_info = crypto_map.get(crypto_currency, crypto_map['crypto_btc'])
        
        # Determine which address to use
        if crypto_currency == 'crypto_btc':
            payout_address = self.btc_payout_address
        else:
            # ETH, USDT, USDC, BNB all use ERC-20/ETH address
            payout_address = self.crypto_payout_address
        
        if not payout_address:
            return {'error': f'No payout address configured for {crypto_info["code"]}'}
        
        # Create unique payment reference
        payment_id = f"BETRIX-{user_id}-{uuid.uuid4().hex[:8].upper()}"
        
        # Calculate crypto amount (simplified - in production use real exchange rates)
        crypto_rates = {
            'BTC': 60000,
            'ETH': 3000,
            'USDT': 1,
            'USDC': 1,
            'BNB': 400
        }
        
        crypto_amount = round(amount_usd / crypto_rates.get(crypto_info['code'], 1), crypto_info['decimals'])
        
        return {
            'success': True,
            'payment_id': payment_id,
            'crypto_currency': crypto_info['code'],
            'network': crypto_info['network'],
            'amount_usd': amount_usd,
            'amount_crypto': crypto_amount,
            'payout_address': payout_address,
            'payment_reference': payment_id,
            'instructions': self._get_payment_instructions(crypto_info['code'], crypto_amount, payout_address, payment_id)
        }
    
    def _get_payment_instructions(self, crypto_code, amount, address, reference):
        """Generate payment instructions for user"""
        return f"""
**Payment Instructions:**

1️⃣ **Send exactly** `{amount} {crypto_code}` to:
`{address}`

2️⃣ **Payment Reference:** `{reference}`

3️⃣ **After sending**, click the confirmation button below

⚠️ **Important:**
• Send ONLY {crypto_code} to this address
• Do NOT send from exchanges (use personal wallet)
• Transaction may take 5-30 minutes to confirm
• Keep your transaction hash for records
        """
    
    def create_nowpayments_payment(self, user_id, amount_usd, crypto_currency, tier):
        """Create NOWPayments crypto payment (alternative method with invoice)"""
        if not self.nowpayments_api_key:
            # Fallback to direct payment
            return self.create_direct_crypto_payment(user_id, amount_usd, crypto_currency, tier)
        
        # Map payment method ID to crypto currency code
        crypto_map = {
            'crypto_btc': 'btc',
            'crypto_eth': 'eth',
            'crypto_usdt': 'usdttrc20',  # USDT on Tron (lowest fees)
            'crypto_usdc': 'usdcerc20',  # USDC on Ethereum
            'crypto_bnb': 'bnbbsc'       # BNB on BSC
        }
        pay_currency = crypto_map.get(crypto_currency, 'btc')
        
        domain = os.getenv('REPLIT_DEV_DOMAIN', 'localhost:5000')
        order_id = f"betrix-{tier}-{user_id}-{uuid.uuid4()}"
        
        headers = {
            "x-api-key": self.nowpayments_api_key,
            "Content-Type": "application/json"
        }
        
        # First, get estimated price in crypto
        try:
            estimate_params = {
                "amount": amount_usd,
                "currency_from": "usd",
                "currency_to": pay_currency
            }
            estimate_response = requests.get(
                "https://api.nowpayments.io/v1/estimate",
                params=estimate_params,
                headers=headers
            )
            estimate_data = estimate_response.json()
            
            if 'estimated_amount' not in estimate_data:
                return {'error': 'Could not estimate crypto amount'}
            
            estimated_amount = estimate_data['estimated_amount']
            
        except Exception as e:
            return {'error': f'Estimation failed: {str(e)}'}
        
        # Create payment
        payload = {
            "price_amount": amount_usd,
            "price_currency": "usd",
            "pay_currency": pay_currency,
            "ipn_callback_url": f"https://{domain}/crypto-webhook",
            "order_id": order_id,
            "order_description": f"BETRIX {tier.upper()} Subscription",
            "success_url": f"https://{domain}/payment-success?tier={tier}",
            "cancel_url": f"https://{domain}/payment-cancel",
            "is_fixed_rate": False,
            "is_fee_paid_by_user": True
        }
        
        try:
            response = requests.post(
                "https://api.nowpayments.io/v1/payment",
                json=payload,
                headers=headers
            )
            result = response.json()
            
            if 'payment_id' in result:
                return {
                    'success': True,
                    'payment_id': result['payment_id'],
                    'payment_url': result.get('invoice_url') or f"https://{domain}/crypto-payment/{result['payment_id']}",
                    'pay_address': result['pay_address'],
                    'pay_amount': result['pay_amount'],
                    'pay_currency': pay_currency.upper(),
                    'order_id': order_id,
                    'estimated_amount': estimated_amount
                }
            else:
                return {'error': result.get('message', 'Payment creation failed')}
        except Exception as e:
            return {'error': str(e)}
    
    def verify_nowpayments_payment(self, payment_id):
        """Verify NOWPayments payment status"""
        if not self.nowpayments_api_key:
            return {'verified': False, 'error': 'NOWPayments not configured'}
        
        headers = {
            "x-api-key": self.nowpayments_api_key
        }
        
        try:
            response = requests.get(
                f"https://api.nowpayments.io/v1/payment/{payment_id}",
                headers=headers
            )
            result = response.json()
            
            # Payment statuses: waiting, confirming, confirmed, sending, partially_paid, finished, failed, refunded, expired
            if result.get('payment_status') in ['finished', 'confirmed']:
                return {
                    'verified': True,
                    'amount': result.get('price_amount'),
                    'currency': result.get('price_currency'),
                    'pay_amount': result.get('pay_amount'),
                    'pay_currency': result.get('pay_currency'),
                    'order_id': result.get('order_id'),
                    'payment_status': result.get('payment_status')
                }
            else:
                return {
                    'verified': False,
                    'status': result.get('payment_status'),
                    'payment_id': payment_id
                }
        except Exception as e:
            return {'verified': False, 'error': str(e)}
    
    def get_available_cryptocurrencies(self):
        """Get list of available cryptocurrencies from NOWPayments"""
        if not self.nowpayments_api_key:
            return []
        
        headers = {
            "x-api-key": self.nowpayments_api_key
        }
        
        try:
            response = requests.get(
                "https://api.nowpayments.io/v1/currencies",
                headers=headers
            )
            return response.json().get('currencies', [])
        except:
            return ['btc', 'eth', 'usdttrc20', 'usdcerc20', 'bnbbsc']
