# 🍕 Pizza Delivery Platform - Django REST API

A complete, production-ready Django REST Framework-based pizza delivery system with user authentication, shopping cart, order management, and admin panel.

## ✨ Features

### 🔐 Authentication System

- **Custom User Model** with phone number as primary identifier
- **OTP-based verification** for secure authentication
- **JWT Token Authentication** for API endpoints
- **Password reset** with OTP verification
- **Telegram Bot Integration** for sending OTP and order notifications

### 🍔 Product Management

- **5 Product Categories**: All, Meat, Vegetarian, Sea products, Mushroom
- **Multiple Sizes** with different prices (Small, Medium, Large)
- **Detailed Product Information**: Name, description, ingredients list
- **Sales Tracking** for popularity ranking
- **Category Filtering** with search functionality
- **Most Popular Products API** - Get 4 best-selling pizzas

### 🛒 Shopping Cart

- **Add/Remove Items** - Easy cart management
- **Update Quantities** - Change item amounts
- **Clear Cart** - Remove all items at once
- **Real-time Totals** - Calculate cart value automatically
- **Per-user Carts** - Each user has their own shopping cart

### 📦 Order Management

- **Order Creation** from cart items
- **Order Tracking** with status updates
- **Status Options**: Pending, Confirmed, Preparing, On the way, Delivered, Cancelled
- **Order History** for users
- **Admin Notifications** via Telegram

### 📰 Content Management

- **Hero Section** for homepage with images and videos
- **News Articles** with multiple images
- **About Page** with rich HTML support
- **Dynamic Content** editable through admin panel

### 👨‍💼 Admin Panel

- **Custom User Management** with phone number field
- **Product Catalog** with size and pricing management
- **Order Monitoring** with complete customer information
- **Status Management** for orders
- **Content Publishing** for news and about pages
- **Advanced Filtering** and search capabilities
- **Inline Editing** for related items

### 🔧 Technical Features

- **RESTful API** with comprehensive endpoints
- **Pagination Support** with configurable page size
- **Search & Filtering** on products
- **CORS Support** for cross-origin requests
- **Comprehensive Serializers** with validation
- **Database Migrations** for easy deployment

---



## 🚀 Quick Start

### Prerequisites

- Python 3.10+
- pip

### Installation

1. **Install dependencies:**

```bash
pip install -r requirements.txt
```

2. **Run migrations:**

```bash
python manage.py makemigrations
python manage.py migrate
```

3. **Create admin user:**

```bash
python manage.py createsuperuser
```

4. **Load sample data (optional):**

```bash
python manage.py load_sample_data
```

5. **Start server:**

```bash
python manage.py runserver
```

Visit:

- **API**: http://localhost:8000/api/
- **Admin**: http://localhost:8000/admin/

---

## 🗄️ Database Models

### User System (2 models)

- `CustomUser` - Extended user with phone authentication
- `OTP` - One-time password verification

### Product System (3 models)

- `Category` - Pizza categories
- `Product` - Pizza products with details
- `ProductSize` - Different sizes with prices

### Content System (3 models)

- `Hero` - Homepage hero section
- `News` - News articles
- `AboutUs` - About page content

### Shopping System (4 models)

- `Cart` - User shopping carts
- `CartItem` - Items in cart
- `Order` - Customer orders
- `OrderItem` - Items in orders

---

## 📡 API Endpoints

### Authentication (5 endpoints)

```
POST   /api/auth/register/          - Register new user
POST   /api/auth/login/             - Login with phone & password
POST   /api/auth/verify-otp/        - Verify OTP code
POST   /api/auth/forgot-password/   - Request password reset
POST   /api/auth/reset-password/    - Reset password with OTP
```

### Products & Categories (4 endpoints)

```
GET    /api/products/               - List all products (filter by category)
GET    /api/products/{id}/          - Get product details
GET    /api/products/popular/       - Get 4 most sold products
GET    /api/categories/             - List all categories
```

### Content (3 endpoints)

```
GET    /api/heroes/                 - Get hero sections
GET    /api/news/                   - Get news articles
GET    /api/about-us/               - Get about page
```

### Cart (5 endpoints, auth required)

```
GET    /api/cart/                   - Get current cart
POST   /api/cart/add_item/          - Add item to cart
POST   /api/cart/update_item/       - Update item quantity
POST   /api/cart/remove_item/       - Remove item from cart
POST   /api/cart/clear/             - Clear all items
```

### Orders (3 endpoints, auth required)

```
GET    /api/orders/                 - List user's orders
GET    /api/orders/{id}/            - Get order details
POST   /api/orders/                 - Create new order
```

---

## 🔑 Authentication

### User Registration

```json
{
  "first_name": "John",
  "last_name": "Doe",
  "email": "john@example.com",
  "phone_number": "+998901234567",
  "password": "securepass123",
  "password_confirm": "securepass123"
}
```

