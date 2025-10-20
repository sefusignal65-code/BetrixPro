import os
import requests
import uuid
from datetime import datetime

class PaymentService:
    """Multi-provider payment service supporting Stripe, Flutterwave, and local methods"""
    
    def __init__(self):
        self.flutterwave_secret = os.getenv("FLUTTERWAVE_SECRET_KEY", "")
        self.stripe_secret = os.getenv("STRIPE_SECRET_KEY", "")
        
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
