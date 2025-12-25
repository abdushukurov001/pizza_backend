# Pizza Delivery API Documentation

## Project Structure

This is a Django REST Framework based Pizza Delivery application with the following features:

### Models

1. **CustomUser** - Extended user model with phone number authentication
2. **OTP** - One-time password for authentication
3. **Hero** - Homepage hero section with images and videos
4. **Category** - Product categories (All, Meat, Vegetarian, Sea products, Mushroom)
5. **Product** - Pizza products with sizes and prices
6. **ProductSize** - Different sizes (Small, Medium, Large) with prices
7. **News** - News and announcements with images
8. **AboutUs** - About page content
9. **Cart** - User shopping cart
10. **CartItem** - Individual items in cart
11. **Order** - User orders
12. **OrderItem** - Individual items in orders

---

## API Endpoints

### Authentication Endpoints

#### 1. Register

```
POST /api/auth/register/

Request:
{
    "first_name": "John",
    "last_name": "Doe",
    "email": "john@example.com",
    "phone_number": "+998901234567",
    "password": "securepass123",
    "password_confirm": "securepass123"
}

Response (201):
{
    "id": 1,
    "first_name": "John",
    "last_name": "Doe",
    "email": "john@example.com",
    "phone_number": "+998901234567",
    "is_active": true
}
```

#### 2. Login

```
POST /api/auth/login/

Request:
{
    "phone_number": "+998901234567",
    "password": "securepass123"
}

Response (200):
{
    "user": {
        "id": 1,
        "first_name": "John",
        "last_name": "Doe",
        "email": "john@example.com",
        "phone_number": "+998901234567"
    },
    "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc...",
    "access": "eyJ0eXAiOiJKV1QiLCJhbGc..."
}
```

#### 3. Verify OTP

```
POST /api/auth/verify-otp/

Request:
{
    "otp_code": "123456",
    "phone_number": "+998901234567"
}

Response (200):
{
    "detail": "OTP verified successfully.",
    "user": {...},
    "refresh": "...",
    "access": "..."
}
```

#### 4. Forgot Password

```
POST /api/auth/forgot-password/

Request:
{
    "phone_number": "+998901234567"
}

Response (200):
{
    "detail": "OTP sent to your phone."
}
```

#### 5. Reset Password

```
POST /api/auth/reset-password/

Request:
{
    "phone_number": "+998901234567",
    "otp_code": "123456",
    "new_password": "newpass123",
    "confirm_password": "newpass123"
}

Response (200):
{
    "detail": "Password reset successfully."
}
```

---

### Product Endpoints

#### Get All Products

```
GET /api/products/

Query Parameters:
- category: Filter by category (all, meat, vegetarian, sea, mushroom)
- search: Search by name or description
- ordering: Order by field (-created_at, -sold_count)

Response (200):
{
    "count": 10,
    "next": null,
    "previous": null,
    "results": [
        {
            "id": 1,
            "name": "Margherita",
            "description": "Classic pizza",
            "ingredients": "Dough, Tomato, Mozzarella, Basil",
            "ingredients_list": ["Dough", "Tomato", "Mozzarella", "Basil"],
            "image": "/media/products/pizza1.jpg",
            "category": 1,
            "category_name": "All",
            "sizes": [
                {
                    "id": 1,
                    "size": "small",
                    "size_display": "Small",
                    "price": "5.00"
                },
                {
                    "id": 2,
                    "size": "medium",
                    "size_display": "Medium",
                    "price": "7.00"
                },
                {
                    "id": 3,
                    "size": "large",
                    "size_display": "Large",
                    "price": "9.00"
                }
            ],
            "sold_count": 150,
            "created_at": "2024-01-01T10:00:00Z"
        }
    ]
}
```

#### Get Single Product

```
GET /api/products/{id}/

Response (200): Same as above with full details
```

#### Get Popular Products (Most Sold)

```
GET /api/products/popular/

Response (200):
{
    "results": [4 most sold products]
}
```

---

### Categories Endpoint

#### Get All Categories

```
GET /api/categories/

Response (200):
{
    "results": [
        {
            "id": 1,
            "name": "all",
            "name_display": "All",
            "description": null
        },
        {
            "id": 2,
            "name": "meat",
            "name_display": "Meat",
            "description": null
        }
    ]
}
```

---

### Cart Endpoints (Requires Authentication)

#### Get Cart

```
GET /api/cart/

Headers: Authorization: Bearer {access_token}

Response (200):
{
    "id": 1,
    "user": 1,
    "items": [
        {
            "id": 1,
            "product": 1,
            "product_name": "Margherita",
            "product_image": "/media/products/pizza1.jpg",
            "size": 2,
            "size_display": "Medium",
            "quantity": 2,
            "price": "7.00",
            "total_price": "14.00"
        }
    ],
    "total_price": "14.00",
    "updated_at": "2024-01-01T10:30:00Z"
}
```

#### Add Item to Cart

```
POST /api/cart/add_item/

Headers: Authorization: Bearer {access_token}

Request:
{
    "product_id": 1,
    "size_id": 2,
    "quantity": 2
}

Response (201): Updated cart object
```

#### Update Cart Item

```
POST /api/cart/update_item/

Headers: Authorization: Bearer {access_token}

Request:
{
    "item_id": 1,
    "quantity": 3
}

Response (200): Updated cart object
```

#### Remove Item from Cart

```
POST /api/cart/remove_item/

Headers: Authorization: Bearer {access_token}

Request:
{
    "item_id": 1
}

Response (200): Updated cart object
```

#### Clear Cart

```
POST /api/cart/clear/

Headers: Authorization: Bearer {access_token}

Response (200): Empty cart object
```

---

### Order Endpoints (Requires Authentication)

#### Get All Orders

```
GET /api/orders/

Headers: Authorization: Bearer {access_token}

Response (200):
{
    "results": [
        {
            "id": 1,
            "user": 1,
            "user_name": "John Doe",
            "address": "123 Main St",
            "status": "pending",
            "status_display": "Pending",
            "items": [...],
            "total_price": "14.00",
            "created_at": "2024-01-01T10:35:00Z",
            "updated_at": "2024-01-01T10:35:00Z"
        }
    ]
}
```

#### Get Single Order

```
GET /api/orders/{id}/

Headers: Authorization: Bearer {access_token}

Response (200): Order details object
```

#### Create Order

```
POST /api/orders/

Headers: Authorization: Bearer {access_token}

Request:
{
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
    "address": "123 Main Street, Apartment 4B"
}

Response (201):
{
    "id": 1,
    "user": 1,
    "user_name": "John Doe",
    "address": "123 Main Street, Apartment 4B",
    "status": "pending",
    "status_display": "Pending",
    "items": [
        {
            "id": 1,
            "product": 1,
            "product_name": "Margherita",
            "size": 2,
            "size_display": "Medium",
            "quantity": 2,
            "price_at_order": "7.00"
        }
    ],
    "total_price": "14.00",
    "created_at": "2024-01-01T10:35:00Z",
    "updated_at": "2024-01-01T10:35:00Z"
}
```

---

### News Endpoints

#### Get All News

```
GET /api/news/

Query Parameters:
- ordering: -created_at (newest first)

Response (200):
{
    "count": 5,
    "results": [
        {
            "id": 1,
            "title": "New Menu Item",
            "description": "We've added new pizzas!",
            "image_1": "/media/news/news1_1.jpg",
            "image_2": "/media/news/news1_2.jpg",
            "created_at": "2024-01-01T10:00:00Z"
        }
    ]
}
```

#### Get Single News

```
GET /api/news/{id}/

Response (200): Single news object
```

---

### Heroes Endpoint

#### Get All Heroes

```
GET /api/heroes/

Response (200):
{
    "results": [
        {
            "id": 1,
            "title": "Welcome to Pizza Palace",
            "description": "Best pizzas in town",
            "image": "/media/hero/hero1.jpg",
            "video": "/media/hero/video.mp4",
            "created_at": "2024-01-01T10:00:00Z"
        }
    ]
}
```

---

### About Us Endpoint

#### Get About Us

```
GET /api/about-us/

Response (200):
{
    "results": [
        {
            "id": 1,
            "title": "About Our Pizzeria",
            "description": "<p>We've been making pizzas since 2020...</p>",
            "image": "/media/about/about1.jpg",
            "updated_at": "2024-01-01T10:00:00Z"
        }
    ]
}
```

---

## Django Admin Features

The Django admin includes:

1. **User Management** - View and manage users with phone numbers
2. **OTP Management** - Monitor OTP codes and expiration
3. **Product Management** - Create/edit products with sizes
4. **Order Management** - View orders with customer info, phone, address, items
5. **Cart Management** - Monitor user carts
6. **Category Management** - Manage product categories
7. **News Management** - Create and manage news articles
8. **About Us Management** - Edit about page content
9. **Hero Management** - Create hero sections

Access at: `http://localhost:8000/admin/`

---

## Installation & Setup

1. **Install dependencies:**

   ```bash
   pip install -r requirements.txt
   ```

2. **Run migrations:**

   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

3. **Create superuser:**

   ```bash
   python manage.py createsuperuser
   ```

4. **Run server:**

   ```bash
   python manage.py runserver
   ```

5. **(Optional) Set up Telegram Bot:**
   - Create a bot with @BotFather on Telegram
   - Set environment variables:
     ```
     TELEGRAM_BOT_TOKEN=your_token
     TELEGRAM_CHAT_ID=your_chat_id
     ```

---

## Features Implemented

✅ Custom User authentication with phone number
✅ OTP-based verification (Telegram Bot integration)
✅ Product management with multiple sizes and prices
✅ Category filtering
✅ Most popular products API (4 most sold)
✅ Shopping cart functionality
✅ Order management with status tracking
✅ Admin panel with custom displays
✅ News and About sections
✅ Hero section for homepage
✅ Comprehensive API endpoints
✅ JWT token authentication
