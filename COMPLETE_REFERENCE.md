# Pizza Delivery Platform - Complete Reference

## 📊 Database Models Reference

### 1. CustomUser (User Authentication)

```
Fields:
- username: CharField (inherited)
- email: EmailField (unique)
- phone_number: CharField (unique, validated with regex)
- first_name: CharField
- last_name: CharField
- password: CharField (hashed)
- is_active: BooleanField
- is_staff: BooleanField
- is_superuser: BooleanField
- date_joined: DateTimeField (auto)
- last_login: DateTimeField (auto)

Relationships:
- OneToOne: Cart
- ForeignKey: Order (reverse)
```

### 2. OTP (One-Time Password)

```
Fields:
- user: ForeignKey(CustomUser, null=True, blank=True)
- email: EmailField (null=True, blank=True)
- phone_number: CharField (null=True, blank=True)
- otp_code: CharField (6 digits)
- is_used: BooleanField (default=False)
- created_at: DateTimeField (auto)
- expires_at: DateTimeField (10 minutes from creation)

Usage:
- Registration OTP
- Password reset OTP
- Email verification
```

### 3. Category (Product Categories)

```
Fields:
- name: CharField (choices)
  Choices:
  - 'all' → 'All'
  - 'meat' → 'Meat'
  - 'vegetarian' → 'Vegetarian'
  - 'sea' → 'Sea products'
  - 'mushroom' → 'Mushroom'
- description: TextField (optional)

Relationships:
- ForeignKey: Product (reverse)
```

### 4. ProductSize (Pizza Sizes & Prices)

```
Fields:
- size: CharField (choices)
  Choices:
  - 'small' → 'Small'
  - 'medium' → 'Medium'
  - 'large' → 'Large'
- price: DecimalField (max_digits=8, decimal_places=2)

Relationships:
- ManyToMany: Product (through Product.sizes)
- CartItem (reverse)
- OrderItem (reverse)
```

### 5. Product (Pizza Products)

```
Fields:
- name: CharField (max=255)
- description: TextField
- ingredients: TextField (comma-separated)
- image: ImageField (upload to 'products/')
- category: ForeignKey(Category)
- sizes: ManyToMany(ProductSize)
- sold_count: IntegerField (default=0)
- created_at: DateTimeField (auto)
- updated_at: DateTimeField (auto)

Methods:
- get_ingredients_list() → List of ingredients

Relationships:
- ForeignKey: Category
- ManyToMany: ProductSize
- CartItem (reverse)
- OrderItem (reverse)
```

### 6. Hero (Homepage Hero Section)

```
Fields:
- title: CharField (max=255)
- description: TextField
- image: ImageField (upload to 'hero/')
- video: FileField (upload to 'hero/', optional)
- created_at: DateTimeField (auto)
- updated_at: DateTimeField (auto)

Usage:
- Homepage hero banner
- Can have video or image or both
```

### 7. News (News Articles)

```
Fields:
- title: CharField (max=255)
- description: TextField
- image_1: ImageField (upload to 'news/')
- image_2: ImageField (upload to 'news/')
- created_at: DateTimeField (auto)
- updated_at: DateTimeField (auto)

Ordering:
- Default: by created_at DESC (newest first)
```

### 8. AboutUs (About Page Content)

```
Fields:
- title: CharField (max=255)
- description: TextField (supports HTML)
- image: ImageField (upload to 'about/')
- updated_at: DateTimeField (auto)

Note:
- Supports HTML tags for rich text formatting
- Single page content (only one record typically)
```

### 9. Cart (User Shopping Cart)

```
Fields:
- user: OneToOne(CustomUser)
- created_at: DateTimeField (auto)
- updated_at: DateTimeField (auto)

Relationships:
- OneToOne: CustomUser
- CartItem (reverse)

Constraints:
- One cart per user
- Automatically created on first login
```

### 10. CartItem (Items in Cart)

```
Fields:
- cart: ForeignKey(Cart)
- product: ForeignKey(Product)
- size: ForeignKey(ProductSize)
- quantity: IntegerField (default=1)
- created_at: DateTimeField (auto)

Constraints:
- Unique: (cart, product, size)
- Cannot have duplicate items with same size

Relationships:
- ForeignKey: Cart
- ForeignKey: Product
- ForeignKey: ProductSize
```

### 11. Order (Customer Orders)

```
Fields:
- user: ForeignKey(CustomUser)
- address: TextField (delivery address)
- status: CharField (choices)
  Choices:
  - 'pending' → 'Pending'
  - 'confirmed' → 'Confirmed'
  - 'preparing' → 'Preparing'
  - 'on_way' → 'On the way'
  - 'delivered' → 'Delivered'
  - 'cancelled' → 'Cancelled'
- total_price: DecimalField (max_digits=10, decimal_places=2)
- created_at: DateTimeField (auto)
- updated_at: DateTimeField (auto)

Relationships:
- ForeignKey: CustomUser
- OrderItem (reverse)

Ordering:
- Default: by created_at DESC (newest first)
```

### 12. OrderItem (Items in Order)

```
Fields:
- order: ForeignKey(Order)
- product: ForeignKey(Product, null=True)
- size: ForeignKey(ProductSize, null=True)
- quantity: IntegerField
- price_at_order: DecimalField (price at time of order)

Purpose:
- Preserves product/price at time of order
- If product/size deleted, order record remains intact
```

---

## 🔌 API Endpoints

### Authentication Endpoints

#### POST /api/auth/register/

**Description**: Register new user
**Auth Required**: No
**Request Body**:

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

**Response**: 201 Created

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

**Notes**:

- Password must match password_confirm
- Phone number must be unique
- Email must be unique
- Generates OTP for verification

---

#### POST /api/auth/login/

**Description**: User login
**Auth Required**: No
**Request Body**:

```json
{
  "phone_number": "+998901234567",
  "password": "securepass123"
}
```

**Response**: 200 OK

```json
{
  "user": {
    "id": 1,
    "first_name": "John",
    "last_name": "Doe",
    "email": "john@example.com",
    "phone_number": "+998901234567",
    "is_active": true
  },
  "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "access": "eyJ0eXAiOiJKV1QiLCJhbGc..."
}
```

**Notes**:

- Returns JWT tokens
- Access token valid for 60 minutes
- Refresh token valid for 7 days
- Auto-creates cart

---

#### POST /api/auth/verify-otp/

**Description**: Verify OTP code
**Auth Required**: No
**Request Body**:

```json
{
  "otp_code": "123456",
  "phone_number": "+998901234567"
}
```

**Response**: 200 OK

```json
{
  "detail": "OTP verified successfully.",
  "user": {...},
  "refresh": "...",
  "access": "..."
}
```

**Errors**:

- 400: OTP has expired
- 400: Invalid OTP

---

#### POST /api/auth/forgot-password/

**Description**: Request password reset
**Auth Required**: No
**Request Body**:

```json
{
  "phone_number": "+998901234567"
}
```

**Response**: 200 OK

```json
{
  "detail": "OTP sent to your phone."
}
```

**Errors**:

- 404: User not found

---

#### POST /api/auth/reset-password/

**Description**: Reset password with OTP
**Auth Required**: No
**Request Body**:

```json
{
  "phone_number": "+998901234567",
  "otp_code": "123456",
  "new_password": "newpass123",
  "confirm_password": "newpass123"
}
```

**Response**: 200 OK

```json
{
  "detail": "Password reset successfully."
}
```

**Errors**:

- 400: Passwords do not match
- 400: OTP expired
- 400: Invalid OTP

---

### Product Endpoints

#### GET /api/products/

**Description**: List all products
**Auth Required**: No
**Query Parameters**:

- `category`: Filter by category (all, meat, vegetarian, sea, mushroom)
- `search`: Search by name/description/ingredients
- `ordering`: Order by field (-created_at, -sold_count)
- `page`: Page number (default=1)

**Response**: 200 OK

```json
{
  "count": 10,
  "next": "http://localhost:8000/api/products/?page=2",
  "previous": null,
  "results": [
    {
      "id": 1,
      "name": "Margherita",
      "description": "Classic pizza...",
      "ingredients": "Dough, Tomato, Mozzarella",
      "ingredients_list": ["Dough", "Tomato", "Mozzarella"],
      "image": "/media/products/pizza1.jpg",
      "category": 1,
      "category_name": "All",
      "sizes": [
        { "id": 1, "size": "small", "size_display": "Small", "price": "5.00" },
        {
          "id": 2,
          "size": "medium",
          "size_display": "Medium",
          "price": "7.00"
        },
        { "id": 3, "size": "large", "size_display": "Large", "price": "9.00" }
      ],
      "sold_count": 150,
      "created_at": "2024-01-01T10:00:00Z"
    }
  ]
}
```

---

#### GET /api/products/{id}/

**Description**: Get single product details
**Auth Required**: No
**Response**: 200 OK (same as list item)

---

#### GET /api/products/popular/

**Description**: Get 4 most sold products
**Auth Required**: No
**Response**: 200 OK

```json
{
  "results": [
    {product details},
    {product details},
    {product details},
    {product details}
  ]
}
```

---

#### GET /api/categories/

**Description**: List all categories
**Auth Required**: No
**Response**: 200 OK

```json
{
  "results": [
    { "id": 1, "name": "all", "name_display": "All", "description": null },
    { "id": 2, "name": "meat", "name_display": "Meat", "description": null },
    {
      "id": 3,
      "name": "vegetarian",
      "name_display": "Vegetarian",
      "description": null
    },
    {
      "id": 4,
      "name": "sea",
      "name_display": "Sea products",
      "description": null
    },
    {
      "id": 5,
      "name": "mushroom",
      "name_display": "Mushroom",
      "description": null
    }
  ]
}
```

---

### Cart Endpoints

#### GET /api/cart/

**Description**: Get user's cart
**Auth Required**: Yes (Bearer token)
**Response**: 200 OK

```json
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

---

#### POST /api/cart/add_item/

**Description**: Add item to cart
**Auth Required**: Yes
**Request Body**:

```json
{
  "product_id": 1,
  "size_id": 2,
  "quantity": 2
}
```

**Response**: 201 Created (returns updated cart)

---

#### POST /api/cart/update_item/

**Description**: Update cart item quantity
**Auth Required**: Yes
**Request Body**:

```json
{
  "item_id": 1,
  "quantity": 3
}
```

**Response**: 200 OK (returns updated cart)

---

#### POST /api/cart/remove_item/

**Description**: Remove item from cart
**Auth Required**: Yes
**Request Body**:

```json
{
  "item_id": 1
}
```

**Response**: 200 OK (returns updated cart)

---

#### POST /api/cart/clear/

**Description**: Clear all cart items
**Auth Required**: Yes
**Request Body**: Empty
**Response**: 200 OK (returns empty cart)

---

### Order Endpoints

#### GET /api/orders/

**Description**: Get user's orders
**Auth Required**: Yes
**Query Parameters**:

- `page`: Page number

**Response**: 200 OK

```json
{
  "count": 1,
  "results": [
    {
      "id": 1,
      "user": 1,
      "user_name": "John Doe",
      "address": "123 Main Street",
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
  ]
}
```

---

#### GET /api/orders/{id}/

**Description**: Get order details
**Auth Required**: Yes
**Response**: 200 OK (single order object)

---

#### POST /api/orders/

**Description**: Create new order
**Auth Required**: Yes
**Request Body**:

```json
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
```

**Response**: 201 Created (returns created order)
**Notes**:

- Clears cart after order creation
- Updates product sold_count
- Calculates total price

---

### Content Endpoints

#### GET /api/heroes/

**Description**: Get hero sections
**Auth Required**: No
**Response**: 200 OK

```json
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

#### GET /api/news/

**Description**: Get news articles
**Auth Required**: No
**Query Parameters**:

- `page`: Page number

**Response**: 200 OK

```json
{
  "count": 1,
  "results": [
    {
      "id": 1,
      "title": "New Menu Items",
      "description": "We've added new pizzas!",
      "image_1": "/media/news/news1_1.jpg",
      "image_2": "/media/news/news1_2.jpg",
      "created_at": "2024-01-01T10:00:00Z"
    }
  ]
}
```

---

#### GET /api/about-us/

**Description**: Get about page
**Auth Required**: No
**Response**: 200 OK

```json
{
  "results": [
    {
      "id": 1,
      "title": "About Our Pizzeria",
      "description": "<p>We've been making pizzas...</p>",
      "image": "/media/about/about1.jpg",
      "updated_at": "2024-01-01T10:00:00Z"
    }
  ]
}
```

---

## 🔐 Authentication

### JWT Tokens

- **Access Token**: Valid for 60 minutes
- **Refresh Token**: Valid for 7 days

### Using Tokens

```bash
Authorization: Bearer YOUR_ACCESS_TOKEN
```

### Refresh Token

```bash
POST /api/token/refresh/
{
  "refresh": "your_refresh_token"
}
```

---

## 📝 Status Codes

| Code | Meaning      | Notes                   |
| ---- | ------------ | ----------------------- |
| 200  | OK           | Successful GET/POST/PUT |
| 201  | Created      | Resource created        |
| 400  | Bad Request  | Invalid input           |
| 404  | Not Found    | Resource not found      |
| 401  | Unauthorized | Missing/invalid token   |
| 403  | Forbidden    | No permission           |
| 500  | Server Error | Internal error          |

---

## 🎯 Workflow Examples

### Complete Shopping Flow

1. **Register**

```bash
POST /api/auth/register/
```

2. **Verify OTP** (Check console for code)

```bash
POST /api/auth/verify-otp/
```

3. **Login** (Get tokens)

```bash
POST /api/auth/login/
```

4. **Browse Products**

```bash
GET /api/products/?category=meat
GET /api/products/popular/
```

5. **Add to Cart**

```bash
POST /api/cart/add_item/
```

6. **View Cart**

```bash
GET /api/cart/
```

7. **Create Order**

```bash
POST /api/orders/
```

8. **Track Order**

```bash
GET /api/orders/{id}/
```

---

End of Reference Document
