"""
Telegram Bot Integration for OTP sending
To use this: set TELEGRAM_BOT_TOKEN and TELEGRAM_CHAT_ID in settings.py
Example:
    TELEGRAM_BOT_TOKEN = '8520435373:AAE_GrQbCxu3QxHF2eCk9Mvd8RdRuVH90J0'
    TELEGRAM_CHAT_ID = '6585599775'
"""

import requests
from django.conf import settings


class TelegramBot:
    """Send messages via Telegram Bot"""
    
    def __init__(self):
        self.token = getattr(settings, 'TELEGRAM_BOT_TOKEN', None)
        self.chat_id = getattr(settings, 'TELEGRAM_CHAT_ID', None)
        self.api_url = f"https://api.telegram.org/bot{self.token}" if self.token else None
    
    def send_otp(self, phone_number, otp_code):
        """Send OTP code via Telegram"""
        if not self.token or not self.chat_id:
            print(f"[TEST MODE] OTP for {phone_number}: {otp_code}")
            return True
        
        message = f"🔐 Your OTP code is: {otp_code}\n📱 Phone: {phone_number}\n⏱️ Valid for 10 minutes."
        
        try:
            response = requests.post(
                f"{self.api_url}/sendMessage",
                json={
                    "chat_id": self.chat_id,
                    "text": message,
                    "parse_mode": "HTML"
                },
                timeout=10
            )
            if response.status_code == 200:
                print(f"✓ OTP sent successfully to {phone_number}")
                return True
            else:
                print(f"✗ Failed to send OTP: {response.text}")
                return False
        except Exception as e:
            print(f"✗ Error sending OTP via Telegram: {str(e)}")
            return False
    
    def send_order_notification(self, order):
        """Send order notification to admin"""
        if not self.token or not self.chat_id:
            print(f"[TEST MODE] Order #{order.id} created")
            return True
        
        user = order.user
        items_text = "\n".join([
            f"• {item.product.name} ({item.size.get_size_display()}) x{item.quantity}"
            for item in order.items.all()
        ])
        
        message = f"""
<b>📦 New Order Received!</b>
━━━━━━━━━━━━━━━━━━━━━
<b>Order ID:</b> #{order.id}
<b>Customer:</b> {user.first_name} {user.last_name}
<b>Phone:</b> {user.phone_number}
<b>Email:</b> {user.email}
<b>Address:</b> {order.address}
━━━━━━━━━━━━━━━━━━━━━
<b>Items:</b>
{items_text}
━━━━━━━━━━━━━━━━━━━━━
<b>Total:</b> ${order.total_price}
<b>Status:</b> {order.get_status_display()}
        """
        
        try:
            response = requests.post(
                f"{self.api_url}/sendMessage",
                json={
                    "chat_id": self.chat_id,
                    "text": message,
                    "parse_mode": "HTML"
                },
                timeout=10
            )
            if response.status_code == 200:
                print(f"✓ Order notification sent for order #{order.id}")
                return True
            else:
                print(f"✗ Failed to send notification: {response.text}")
                return False
        except Exception as e:
            print(f"✗ Error sending notification via Telegram: {str(e)}")
            return False


# Create a singleton instance
telegram_bot = TelegramBot()
