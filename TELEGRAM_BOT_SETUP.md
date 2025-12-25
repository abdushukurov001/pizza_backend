# 🤖 Telegram Bot OTP Integration - Pizza Delivery Platform

## 📋 Overview
The Pizza Delivery Platform now has complete Telegram Bot integration for:
- ✅ OTP (One-Time Password) sending on user registration
- ✅ OTP sending on forgot password requests
- ✅ Order notifications to admin

## ⚙️ Configuration

### 1. Get Your Telegram Bot Credentials

#### Step 1: Create a Telegram Bot
1. Open Telegram and search for `@BotFather`
2. Send the message `/newbot`
3. Follow the instructions to create a new bot
4. BotFather will provide you with:
   - **Bot Token**: `123456:ABC-DEF1234ghIkl-zyx57W2v1u123ew11`

#### Step 2: Get Your Chat ID
1. Send any message to your bot
2. Visit: `https://api.telegram.org/bot<YOUR_BOT_TOKEN>/getUpdates`
   - Replace `<YOUR_BOT_TOKEN>` with your actual token
3. Look for `"chat"` object and note the `"id"` value

### 2. Configure in Django Settings

Add your credentials to `pizza/settings.py`:

```python
# Telegram Bot Configuration
TELEGRAM_BOT_TOKEN = 'YOUR_BOT_TOKEN_HERE'
TELEGRAM_CHAT_ID = 'YOUR_CHAT_ID_HERE'
```

**Current Configuration:**
- **Bot Token**: `8520435373:AAE_GrQbCxu3QxHF2eCk9Mvd8RdRuVH90J0`
- **Chat ID**: `6585599775`

## 📝 Features

### OTP Sending on Registration
When a new user registers via `/api/auth/register/`:
1. User account is created
2. OTP code is generated (6 digits)
3. OTP is sent via Telegram Bot with:
   - 🔐 OTP code
   - 📱 Phone number
   - ⏱️ Validity period (10 minutes)

**Example Message:**
```
🔐 Your OTP code is: 123456
📱 Phone: +998941606976
⏱️ Valid for 10 minutes.
```

### OTP Sending on Forgot Password
When user requests password reset via `/api/auth/forgot-password/`:
1. OTP code is generated and stored
2. OTP is sent via Telegram Bot
3. User must verify OTP via `/api/auth/reset-password/`

### Order Notifications
When a customer creates an order via `/api/orders/` (POST):
1. Order is created with items and total price
2. Notification is sent to admin with:
   - 📦 Order ID
   - 👤 Customer details (name, phone, email)
   - 📍 Delivery address
   - 🛒 Items list with quantities
   - 💰 Total price
   - ✅ Order status

**Example Notification:**
```
📦 New Order Received!
━━━━━━━━━━━━━━━━━━━━━
Order ID: #42
Customer: John Doe
Phone: +998941606976
Email: john@example.com
Address: Tashkent, 123 Main St
━━━━━━━━━━━━━━━━━━━━━
Items:
• Margherita Pizza (Large) x2
• Caesar Salad (Medium) x1
━━━━━━━━━━━━━━━━━━━━━
Total: $45.99
Status: Pending
```

## 🧪 Test Mode

If `TELEGRAM_BOT_TOKEN` or `TELEGRAM_CHAT_ID` are not set in settings:
- **Test mode is activated**
- OTP codes are printed to console instead of sending to Telegram
- Useful for development without Telegram setup

Console output:
```
[TEST MODE] OTP for +998941606976: 123456
```

## 🔌 API Endpoints Using Telegram Bot

### 1. User Registration
**Endpoint:** `POST /api/auth/register/`
```json
{
  "phone_number": "+998941606976",
  "email": "user@example.com",
  "password": "password123",
  "first_name": "John",
  "last_name": "Doe"
}
```
**Response:** User created, OTP sent via Telegram

### 2. Forgot Password
**Endpoint:** `POST /api/auth/forgot-password/`
```json
{
  "phone_number": "+998941606976"
}
```
**Response:** OTP sent via Telegram

### 3. Reset Password
**Endpoint:** `POST /api/auth/reset-password/`
```json
{
  "phone_number": "+998941606976",
  "otp_code": "123456",
  "new_password": "newpassword123",
  "confirm_password": "newpassword123"
}
```
**Response:** Password reset successfully

### 4. Create Order (Triggers Admin Notification)
**Endpoint:** `POST /api/orders/` (Authenticated)
```json
{
  "address": "Tashkent, 123 Main Street",
  "items": [
    {
      "product_id": 1,
      "size_id": 1,
      "quantity": 2
    }
  ]
}
```
**Response:** Order created, notification sent to admin via Telegram

## 📚 Code Implementation

### TelegramBot Class
Located in `config/telegram_bot.py`:

```python
class TelegramBot:
    def send_otp(self, phone_number, otp_code):
        """Send OTP code via Telegram"""
        
    def send_order_notification(self, order):
        """Send order notification to admin"""
```

### Integration Points
1. **RegisterView** (`config/views.py`): 
   - Calls `telegram_bot.send_otp()` after user creation

2. **ForgotPasswordView** (`config/views.py`):
   - Calls `telegram_bot.send_otp()` when OTP is generated

3. **OrderViewSet** (`config/views.py`):
   - Calls `telegram_bot.send_order_notification()` when order is created

## 🚀 Production Deployment

For production, use environment variables:

```bash
export TELEGRAM_BOT_TOKEN="your_bot_token_here"
export TELEGRAM_CHAT_ID="your_chat_id_here"
```

Update `pizza/settings.py`:
```python
import os

TELEGRAM_BOT_TOKEN = os.getenv('TELEGRAM_BOT_TOKEN')
TELEGRAM_CHAT_ID = os.getenv('TELEGRAM_CHAT_ID')
```

## ⚠️ Error Handling

If Telegram API fails:
- ✅ Errors are caught and logged to console
- ✅ API still responds successfully to user
- ✅ OTP is stored in database even if message fails

Console error example:
```
✗ Error sending OTP via Telegram: Connection timeout
```

## 📦 Dependencies

Required packages:
- `requests` (for Telegram API calls)
- `Django` (framework)
- `djangorestframework` (API)

Install with:
```bash
pip install requests
```

## 🔐 Security Notes

1. **Bot Token Protection**: Keep bot token secret (never commit to Git)
2. **Chat ID Privacy**: Admin chat ID should be confidential
3. **OTP Expiry**: All OTPs expire after 10 minutes
4. **One-Time Use**: Each OTP can only be used once

## 📊 Testing the Integration

### Using Swagger UI
1. Go to `http://localhost:8000/api/docs/`
2. Find authentication endpoints
3. Test with `/api/auth/register/`
4. Check Telegram bot for OTP message

### Using cURL
```bash
curl -X POST http://localhost:8000/api/auth/register/ \
  -H "Content-Type: application/json" \
  -d '{
    "phone_number": "+998941606976",
    "email": "test@example.com",
    "password": "test123",
    "first_name": "Test",
    "last_name": "User"
  }'
```

## 💡 Tips

1. **For Development**: Leave credentials empty to use test mode
2. **For Testing**: Use a personal Telegram account as chat ID
3. **For Production**: Use environment variables for credentials
4. **Monitoring**: Check console logs for "✓ OTP sent successfully" messages

## 🆘 Troubleshooting

### OTP Not Sending?
1. Check if `TELEGRAM_BOT_TOKEN` is set in settings
2. Verify bot token is correct
3. Check Telegram bot hasn't been blocked
4. Look at console for error messages

### "ModuleNotFoundError: No module named 'requests'"
```bash
pip install requests
```

### "Invalid Token" Error
- Verify token from `@BotFather` is correct
- Make sure it's between quotes in settings.py

## 📞 Support

For issues or questions:
1. Check console output for detailed error messages
2. Review Telegram API documentation: https://core.telegram.org/bots/api
3. Ensure bot has permission to send messages

---

**Last Updated**: December 25, 2025
**Version**: 1.0.0
**Status**: ✅ Production Ready
