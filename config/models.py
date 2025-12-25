from django.db import models
from django.contrib.auth.models import AbstractUser, UserManager
from django.core.validators import RegexValidator
import json

# Custom User Manager
class CustomUserManager(UserManager):
    def create_superuser(self, phone_number, email, password=None, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        
        if not phone_number:
            raise ValueError('Phone number is required')
        if not email:
            raise ValueError('Email is required')
        
        return self.create_user(phone_number, email, password, **extra_fields)
    
    def create_user(self, phone_number, email, password=None, **extra_fields):
        if not phone_number:
            raise ValueError('Phone number is required')
        if not email:
            raise ValueError('Email is required')
        
        email = self.normalize_email(email)
        user = self.model(phone_number=phone_number, email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

# Custom User Model
class CustomUser(AbstractUser):
    username = models.CharField(max_length=150, unique=True, blank=True, null=True)
    phone_regex = RegexValidator(
        regex=r'^\+?1?\d{9,15}$',
        message='Phone number must be entered in the format: +999999999. Up to 15 digits allowed.'
    )
    phone_number = models.CharField(validators=[phone_regex], max_length=17, unique=True, blank=True, null=True)
    email = models.EmailField(unique=True, blank=True, null=True)
    
    USERNAME_FIELD = 'phone_number'
    REQUIRED_FIELDS = ['email']
    
    objects = CustomUserManager()
    
    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.phone_number})"


# OTP Model for Two-Factor Authentication
class OTP(models.Model):
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE, null=True, blank=True)
    email = models.EmailField(null=True, blank=True)
    phone_number = models.CharField(max_length=17, null=True, blank=True)
    otp_code = models.CharField(max_length=6)
    is_used = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    expires_at = models.DateTimeField()
    
    def __str__(self):
        return f"OTP for {self.phone_number or self.email}"


# Hero Model
class Hero(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField()
    image = models.ImageField(upload_to='hero/')
    video = models.FileField(upload_to='hero/', null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Hero'
        verbose_name_plural = 'Heroes'
    
    def __str__(self):
        return self.title


# Category Model
class Category(models.Model):
    CATEGORY_CHOICES = [
        ('meat', 'Meat'),
        ('vegetarian', 'Vegetarian'),
        ('sea', 'Sea products'),
        ('mushroom', 'Mushroom'),
    ]
    
    name = models.CharField(
        max_length=50,
        choices=CATEGORY_CHOICES,
        unique=True
    )
    description = models.TextField(blank=True, null=True)
    
    class Meta:
        verbose_name = 'Category'
        verbose_name_plural = 'Categories'
    
    def __str__(self):
        return self.get_name_display()


# Product Size Model
class ProductSize(models.Model):
    SIZE_CHOICES = [
        ('small', 'Small'),
        ('medium', 'Medium'),
        ('large', 'Large'),
    ]
    
    size = models.CharField(max_length=20, choices=SIZE_CHOICES)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    
    class Meta:
        verbose_name = 'Product Size'
        verbose_name_plural = 'Product Sizes'
    
    def __str__(self):
        return f"{self.get_size_display()} - ${self.price}"


# Product Model
class Product(models.Model):
    name = models.CharField(max_length=255)
    description = models.TextField()
    ingredients = models.TextField(help_text="List ingredients separated by commas")
    image = models.ImageField(upload_to='products/')
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='products')
    sizes = models.ManyToManyField(ProductSize, help_text="Select available sizes for this product")
    sold_count = models.IntegerField(default=0, help_text="Total number of units sold")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Product'
        verbose_name_plural = 'Products'
        ordering = ['-sold_count']
    
    def __str__(self):
        return self.name
    
    def get_ingredients_list(self):
        return [ing.strip() for ing in self.ingredients.split(',')]


# News Model
class News(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField()
    image_1 = models.ImageField(upload_to='news/')
    image_2 = models.ImageField(upload_to='news/')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'News'
        verbose_name_plural = 'News'
        ordering = ['-created_at']
    
    def __str__(self):
        return self.title


# About Us Model
class AboutUs(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField(help_text="Use HTML tags for rich text")
    image = models.ImageField(upload_to='about/')
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'About Us'
        verbose_name_plural = 'About Us'
    
    def __str__(self):
        return self.title


# Cart Model
class Cart(models.Model):
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE, related_name='cart')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"Cart for {self.user.first_name} {self.user.last_name}"


# Cart Item Model
class CartItem(models.Model):
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    size = models.ForeignKey(ProductSize, on_delete=models.SET_NULL, null=True)
    quantity = models.IntegerField(default=1)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ('cart', 'product', 'size')
    
    def __str__(self):
        return f"{self.product.name} ({self.size.get_size_display()}) x{self.quantity}"


# Order Model
class Order(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('preparing', 'Preparing'),
        ('on_way', 'On the way'),
        ('delivered', 'Delivered'),
        ('cancelled', 'Cancelled'),
    ]
    
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='orders')
    address = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    total_price = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Order'
        verbose_name_plural = 'Orders'
        ordering = ['-created_at']
    
    def __str__(self):
        return f"Order #{self.id} - {self.user.first_name} {self.user.last_name}"


# Order Item Model
class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Product, on_delete=models.SET_NULL, null=True)
    size = models.ForeignKey(ProductSize, on_delete=models.SET_NULL, null=True)
    quantity = models.IntegerField()
    price_at_order = models.DecimalField(max_digits=8, decimal_places=2)
    
    def __str__(self):
        return f"{self.product.name} x{self.quantity}"



class SocialMedia(models.Model):
    name = models.CharField(max_length=100)
    icon = models.ImageField(upload_to="social_media/")
    url = models.URLField()

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Social Media"
        verbose_name_plural = "Social Media List"
        ordering = ["-created_at"]

    def __str__(self):
        return self.name
