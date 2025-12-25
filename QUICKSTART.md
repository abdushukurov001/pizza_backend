# Pizza Delivery API - Quick Start

## 🚀 Get Started in 5 Minutes

### Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 2: Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### Step 3: Create Admin User

```bash
python manage.py createsuperuser
```

### Step 4: Load Sample Data (Optional)

```bash
python manage.py load_sample_data
```

### Step 5: Start Server

```bash
python manage.py runserver
```

---

## 📋 Quick API Examples

### 1️⃣ Register

```bash
curl -X POST http://localhost:8000/api/auth/register/ \
  -H "Content-Type: application/json" \
  -d '{
    "first_name": "John",
    "last_name": "Doe",
    "email": "john@example.com",
    "phone_number": "+998901234567",
    "password": "test1234",
    "password_confirm": "test1234"
  }'
```

**Response:**

```json
{
  "id": 1,
  "first_name": "John",
  "last_name": "Doe",
  "email": "john@example.com",
  "phone_number": "+998901234567",
  "is_active": true
}
```

💡 **Check console for OTP code**

### 2️⃣ Verify OTP

```bash
curl -X POST http://localhost:8000/api/auth/verify-otp/ \
  -H "Content-Type: application/json" \
  -d '{
    "otp_code": "123456",
    "phone_number": "+998901234567"
  }'
```

**Response:**

```json
{
  "detail": "OTP verified successfully.",
  "user": {...},
  "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "access": "eyJ0eXAiOiJKV1QiLCJhbGc..."
}
```

### 3️⃣ Login

```bash
curl -X POST http://localhost:8000/api/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{
    "phone_number": "+998901234567",
    "password": "test1234"
  }'
```

**Response:** Same as above

### 4️⃣ Get All Products

```bash
curl http://localhost:8000/api/products/ \
  -H "Accept: application/json"
```

### 5️⃣ Get Popular Products (4 most sold)

```bash
curl http://localhost:8000/api/products/popular/ \
  -H "Accept: application/json"
```

### 6️⃣ Filter by Category

```bash
# Meat
curl http://localhost:8000/api/products/?category=meat

# Vegetarian
curl http://localhost:8000/api/products/?category=vegetarian

# Sea products
curl http://localhost:8000/api/products/?category=sea

# Mushroom
curl http://localhost:8000/api/products/?category=mushroom
```

### 7️⃣ Add to Cart

```bash
TOKEN="your_access_token_here"

curl -X POST http://localhost:8000/api/cart/add_item/ \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "product_id": 1,
    "size_id": 2,
    "quantity": 2
  }'
```

### 8️⃣ Get Cart

```bash
TOKEN="your_access_token_here"

curl http://localhost:8000/api/cart/ \
  -H "Authorization: Bearer $TOKEN"
```

### 9️⃣ Create Order

```bash
TOKEN="your_access_token_here"

curl -X POST http://localhost:8000/api/orders/ \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "items": [
      {
        "product_id": 1,
        "size_id": 2,
        "quantity": 2
      },
      {
        "product_id": 2,
        "size_id": 1,
        "quantity": 1
      }
    ],
    "address": "123 Main Street, Apt 4B"
  }'
```

### 🔟 Get Orders

```bash
TOKEN="your_access_token_here"

curl http://localhost:8000/api/orders/ \
  -H "Authorization: Bearer $TOKEN"
```

---

## 📊 Django Admin

### Access Admin Panel

- URL: `http://localhost:8000/admin/`
- Login with superuser credentials created in Step 3

### Admin Features:

- ✅ **Users** - Manage user accounts
- ✅ **Orders** - View/edit orders with full customer details
- ✅ **Products** - Create/edit pizzas with sizes
- ✅ **Categories** - Manage categories
- ✅ **Cart** - Monitor shopping carts
- ✅ **News** - Create news articles
- ✅ **Hero** - Create hero sections
- ✅ **About Us** - Edit about page

---

## 📱 Test Data

### Test Phone Numbers

```
+998901234567
+998912345678
+998923456789
+11234567890
+44123456789
```

### Test Categories

- `all` - All products
- `meat` - Meat pizzas
- `vegetarian` - Vegetarian options
- `sea` - Seafood pizzas
- `mushroom` - Mushroom pizzas

### Test Sizes

- `small` - 25cm pizza
- `medium` - 30cm pizza
- `large` - 35cm pizza

---

## 🔐 Authentication

All protected endpoints require Bearer token:

```bash
curl http://localhost:8000/api/protected-endpoint/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

### Token Expiration

- **Access Token**: 60 minutes
- **Refresh Token**: 7 days

### Refresh Token

```bash
curl -X POST http://localhost:8000/api/token/refresh/ \
  -H "Content-Type: application/json" \
  -d '{"refresh": "your_refresh_token"}'
```

---

## 🛠️ Useful Commands

```bash
# Create migrations
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Load sample data
python manage.py load_sample_data

# Create superuser
python manage.py createsuperuser

# Run development server
python manage.py runserver

# Run tests
python manage.py test

# Check for issues
python manage.py check

# Create shell
python manage.py shell
```

---

## 🚨 Troubleshooting

### ModuleNotFoundError: No module named 'rest_framework'

```bash
pip install -r requirements.txt
```

### Pillow not installed

```bash
pip install Pillow
```

### Port 8000 already in use

```bash
python manage.py runserver 8001
```

### Database locked

```bash
rm db.sqlite3
python manage.py migrate
```

---

## 📚 Full Documentation

- See **API_DOCUMENTATION.md** for complete API reference
- See **SETUP_GUIDE.md** for detailed setup instructions

---

## ✅ Features Included

- ✅ Custom user authentication with phone number
- ✅ OTP verification (console + Telegram)
- ✅ 5 product categories
- ✅ 3 pizza sizes with prices
- ✅ Shopping cart with add/remove/update
- ✅ Order management
- ✅ Most popular products (4 items)
- ✅ Admin panel
- ✅ News section
- ✅ Hero section
- ✅ About page
- ✅ Telegram integration ready
- ✅ JWT authentication
- ✅ CORS support

---

## 🎯 Next Steps

1. Run the project and test the API
2. Create admin user and explore admin panel
3. Load sample data
4. Try registration and login
5. Test products and cart
6. Create an order
7. Check admin panel for order details

Enjoy! 🍕
