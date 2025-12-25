# Pizza Delivery Project - Setup Guide

## Project Overview

A complete Django REST Framework-based pizza delivery application with:

- User authentication via phone number with OTP verification
- Product management with multiple sizes and prices
- Category filtering for products
- Shopping cart functionality
- Order management system
- Admin panel with custom displays
- Telegram bot integration for OTP and order notifications

---

## Project Structure

```
pizza/
├── config/                  # Main app
│   ├── models.py           # All database models
│   ├── views.py            # API views and viewsets
│   ├── serializers.py      # DRF serializers
│   ├── admin.py            # Django admin customization
│   ├── urls.py             # App-specific URLs
│   ├── telegram_bot.py     # Telegram integration
│   ├── migrations/         # Database migrations
│   └── management/         # Management commands
├── pizza/                   # Project settings
│   ├── settings.py         # Django settings
│   ├── urls.py             # Main URL routing
│   ├── wsgi.py
│   └── asgi.py
├── manage.py               # Django management
├── requirements.txt        # Python dependencies
└── API_DOCUMENTATION.md    # API reference
```

---

## Installation & Setup

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

Required packages:

- Django==6.0
- djangorestframework==3.16.1
- djangorestframework_simplejwt==5.5.1
- django-cors-headers==4.9.0
- Pillow==10.1.0
- python-telegram-bot==21.0

### 2. Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 3. Create Superuser

```bash
python manage.py createsuperuser
```

Then enter:

- Username: (use phone number is recommended)
- Email: your-email@example.com
- First name: Your First Name
- Last name: Your Last Name
- Phone number: +998901234567
- Password: your-secure-password

### 4. Run Development Server

```bash
python manage.py runserver
```

The server will start at `http://localhost:8000`

---

## Configuration

### Django Settings

All configurations are in `pizza/settings.py`:

```python
# Custom User Model
AUTH_USER_MODEL = 'config.CustomUser'

# JWT Token Settings
SIMPLE_JWT = {
    "ACCESS_TOKEN_LIFETIME": timedelta(minutes=60),
    "REFRESH_TOKEN_LIFETIME": timedelta(days=7),
}

# DRF Configuration
REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': (
        'rest_framework_simplejwt.authentication.JWTAuthentication',
    ),
    'DEFAULT_PAGINATION_CLASS': 'rest_framework.pagination.PageNumberPagination',
    'PAGE_SIZE': 10
}
```

### Optional: Telegram Bot Setup

To enable Telegram notifications for OTP and orders:

1. Create a Telegram bot via @BotFather
2. Get your bot token and chat ID
3. Set environment variables or add to `.env`:

```bash
export TELEGRAM_BOT_TOKEN='your_bot_token'
export TELEGRAM_CHAT_ID='your_chat_id'
```

Or add to `pizza/settings.py`:

```python
import os
from dotenv import load_dotenv

load_dotenv()

TELEGRAM_BOT_TOKEN = os.getenv('TELEGRAM_BOT_TOKEN', None)
TELEGRAM_CHAT_ID = os.getenv('TELEGRAM_CHAT_ID', None)
```

If not configured, OTP codes will be printed to console for testing.

---

## Database Models

### User System

**CustomUser** - Extended user model

- phone_number (unique, required)
- email (unique, required)
- first_name, last_name
- password
- is_active, is_staff, is_superuser
- date_joined, last_login

**OTP** - One-time passwords

- user (FK to CustomUser)
- otp_code
- phone_number or email
- is_used
- created_at, expires_at

### Product System

**Category** - Pizza categories

- name: choices (all, meat, vegetarian, sea, mushroom)
- description

**ProductSize** - Available sizes

- size: choices (small, medium, large)
- price

**Product** - Pizza products

- name, description
- ingredients (comma-separated)
- image
- category (FK)
- sizes (M2M to ProductSize)
- sold_count (for popularity ranking)

### Content System

**Hero** - Homepage hero section

- title, description
- image, video
- created_at, updated_at

**News** - News articles

- title, description
- image_1, image_2
- created_at, updated_at

**AboutUs** - About page

- title, description (with HTML support)
- image
- updated_at

### Shopping System

**Cart** - User shopping carts

- user (OneToOne to CustomUser)
- created_at, updated_at

**CartItem** - Items in cart

- cart (FK), product (FK), size (FK)
- quantity
- created_at

**Order** - Customer orders

- user (FK to CustomUser)
- address
- status: choices (pending, confirmed, preparing, on_way, delivered, cancelled)
- total_price
- created_at, updated_at

**OrderItem** - Items in order

- order (FK), product (FK), size (FK)
- quantity
- price_at_order

---

## API Endpoints

### Authentication

| Method | Endpoint                     | Description                 |
| ------ | ---------------------------- | --------------------------- |
| POST   | `/api/auth/register/`        | Register new user           |
| POST   | `/api/auth/login/`           | Login with phone & password |
| POST   | `/api/auth/verify-otp/`      | Verify OTP code             |
| POST   | `/api/auth/forgot-password/` | Request password reset OTP  |
| POST   | `/api/auth/reset-password/`  | Reset password with OTP     |

### Products & Categories

| Method | Endpoint                 | Description                            |
| ------ | ------------------------ | -------------------------------------- |
| GET    | `/api/products/`         | List all products (filter by category) |
| GET    | `/api/products/{id}/`    | Get product details                    |
| GET    | `/api/products/popular/` | Get 4 most sold products               |
| GET    | `/api/categories/`       | List all categories                    |

### Content

| Method | Endpoint         | Description            |
| ------ | ---------------- | ---------------------- |
| GET    | `/api/heroes/`   | Get hero sections      |
| GET    | `/api/news/`     | Get news articles      |
| GET    | `/api/about-us/` | Get about page content |

### Shopping Cart (Auth Required)

| Method | Endpoint                 | Description           |
| ------ | ------------------------ | --------------------- |
| GET    | `/api/cart/`             | Get current cart      |
| POST   | `/api/cart/add_item/`    | Add item to cart      |
| POST   | `/api/cart/update_item/` | Update item quantity  |
| POST   | `/api/cart/remove_item/` | Remove item from cart |
| POST   | `/api/cart/clear/`       | Clear all cart items  |

### Orders (Auth Required)

| Method | Endpoint            | Description        |
| ------ | ------------------- | ------------------ |
| GET    | `/api/orders/`      | List user's orders |
| GET    | `/api/orders/{id}/` | Get order details  |
| POST   | `/api/orders/`      | Create new order   |

---

## Django Admin Features

Access admin at: `http://localhost:8000/admin/`

### Features:

1. **User Management**

   - View/edit user profiles
   - Phone number and email management
   - Activity logs

2. **Product Management**

   - Create/edit products
   - Add multiple sizes with different prices
   - Manage ingredients
   - Track sales count

3. **Order Management** (Fully Customized)

   - View all orders with customer details
   - Display customer name, phone, address
   - Show ordered items with quantities
   - Change order status (pending → confirmed → preparing → on_way → delivered)
   - Filter by status and date
   - Inline order items display

4. **Cart Management**

   - Monitor active shopping carts
   - View cart items and quantities

5. **Content Management**

   - Create hero sections
   - Publish news articles with images
   - Edit about page content
   - Add categories

6. **OTP Management**
   - Monitor OTP usage
   - View expiration times
   - Check delivery status

---

## Example API Usage

### 1. Register User

```bash
curl -X POST http://localhost:8000/api/auth/register/ \
  -H "Content-Type: application/json" \
  -d '{
    "first_name": "John",
    "last_name": "Doe",
    "email": "john@example.com",
    "phone_number": "+998901234567",
    "password": "securepass123",
    "password_confirm": "securepass123"
  }'
```

### 2. Login

```bash
curl -X POST http://localhost:8000/api/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{
    "phone_number": "+998901234567",
    "password": "securepass123"
  }'
```

Response will include `access` token to use in subsequent requests.

### 3. Get Products

```bash
curl -X GET "http://localhost:8000/api/products/?category=meat" \
  -H "Accept: application/json"
```

### 4. Add to Cart

```bash
curl -X POST http://localhost:8000/api/cart/add_item/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "product_id": 1,
    "size_id": 2,
    "quantity": 2
  }'
```

### 5. Create Order

```bash
curl -X POST http://localhost:8000/api/orders/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "items": [
      {
        "product_id": 1,
        "size_id": 2,
        "quantity": 2
      }
    ],
    "address": "123 Main Street, Apartment 4B"
  }'
```

---

## Features Implemented ✅

- ✅ Custom user authentication with phone number
- ✅ OTP-based email/phone verification
- ✅ Telegram bot integration (test mode included)
- ✅ Product catalog with filtering by category
- ✅ Multiple sizes with different prices
- ✅ Shopping cart functionality
- ✅ Order placement and management
- ✅ Most popular products API (4 products)
- ✅ Admin panel with full customization
- ✅ News and announcements
- ✅ About page with rich text
- ✅ Hero section for homepage
- ✅ JWT token authentication
- ✅ Comprehensive API endpoints

---

## Testing

### Test User Registration

Use any valid phone number format:

- +998901234567
- 998901234567
- +11234567890

### Test OTP

OTP will be:

- Printed to console (test mode)
- Sent to Telegram (if bot configured)
- Valid for 10 minutes

### Test Admin Panel

1. Go to `http://localhost:8000/admin/`
2. Login with superuser credentials
3. Explore all models and features

---

## File Structure Detail

### models.py (250+ lines)

Defines all 12 models with relationships, validators, and methods.

### views.py (350+ lines)

Implements:

- 5 authentication views
- 4 viewsets for products/content
- 2 viewsets for cart/orders
- Popular products endpoint
- Custom actions for cart items

### serializers.py (300+ lines)

Complete serializers for all models with proper field validation.

### admin.py (280+ lines)

Customized admin interface with:

- Custom list displays
- Inline editing
- Advanced filtering
- Fieldset organization
- Read-only fields

### telegram_bot.py (80+ lines)

Telegram integration for notifications.

---

## Troubleshooting

### Issue: ImageField error

**Solution:** Install Pillow

```bash
pip install Pillow
```

### Issue: CustomUser not found

**Solution:** Make sure to run migrations

```bash
python manage.py migrate
```

### Issue: Admin not working

**Solution:** Create superuser

```bash
python manage.py createsuperuser
```

### Issue: OTP not sending

**Solution:** Check if Telegram bot is configured, otherwise check console output.

---

## Next Steps

1. ✅ Create frontend (React/Vue/Flutter app)
2. ✅ Integrate payment gateway
3. ✅ Add email notifications
4. ✅ Implement Google Maps for delivery tracking
5. ✅ Add product reviews and ratings
6. ✅ Implement referral system
7. ✅ Add real-time order tracking with WebSocket

---

## Support

For API documentation, see: [API_DOCUMENTATION.md](API_DOCUMENTATION.md)
