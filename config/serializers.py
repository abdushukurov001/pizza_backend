from rest_framework import serializers
from django.contrib.auth import authenticate
from .models import (
    CustomUser, OTP, Hero, Category, Product, ProductSize, News, AboutUs,
    Cart, CartItem, Order, OrderItem, SocialMedia
)
from rest_framework_simplejwt.tokens import RefreshToken
from drf_spectacular.utils import extend_schema_field


# User Serializers
class CustomUserSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomUser
        fields = ['id', 'first_name', 'last_name', 'email', 'phone_number', 'is_active']


class OrderItemInputSerializer(serializers.Serializer):
    product_id = serializers.IntegerField()
    size_id = serializers.IntegerField()
    quantity = serializers.IntegerField(min_value=1)

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=6)
    password_confirm = serializers.CharField(write_only=True, min_length=6)
    
    class Meta:
        model = CustomUser
        fields = ['first_name', 'last_name', 'email', 'phone_number', 'password', 'password_confirm']
    
    def validate(self, data):
        if data['password'] != data['password_confirm']:
            raise serializers.ValidationError({"password": "Passwords do not match."})
        return data
    
    def create(self, validated_data):
        validated_data.pop('password_confirm')
        password = validated_data.pop('password')
        user = CustomUser.objects.create_user(**validated_data, password=password)
        return user


class LoginSerializer(serializers.Serializer):
    phone_number = serializers.CharField()
    password = serializers.CharField(write_only=True)
    
    def validate(self, data):
        user = authenticate(
            phone_number=data['phone_number'],
            password=data['password']
        )
        if not user:
            raise serializers.ValidationError({"detail": "Invalid credentials."})
        data['user'] = user
        return data


class OTPSerializer(serializers.ModelSerializer):
    class Meta:
        model = OTP
        fields = ['otp_code', 'phone_number', 'email']


class CartRemoveItemSerializer(serializers.Serializer):
    item_id = serializers.IntegerField()
    

class CartUpdateItemSerializer(serializers.Serializer):
    item_id = serializers.IntegerField()
    quantity = serializers.IntegerField()

class CartClearSerializer(serializers.Serializer):
    confirm = serializers.BooleanField(
        default=True,
        help_text="Confirm cart clear action"
    )


# Product Serializers
class ProductSizeSerializer(serializers.ModelSerializer):
    size_display = serializers.CharField(source='get_size_display', read_only=True)
    
    class Meta:
        model = ProductSize
        fields = ['id', 'size', 'size_display', 'price']

class ForgotPasswordSerializer(serializers.Serializer):
    phone_number = serializers.CharField()

class CategorySerializer(serializers.ModelSerializer):
    name_display = serializers.CharField(source='get_name_display', read_only=True)
    
    class Meta:
        model = Category
        fields = ['id', 'name', 'name_display', 'description']

class ResetPasswordSerializer(serializers.Serializer):
    phone_number = serializers.CharField()
    otp_code = serializers.CharField()
    new_password = serializers.CharField(min_length=6)
    confirm_password = serializers.CharField(min_length=6)

    def validate(self, data):
        if data["new_password"] != data["confirm_password"]:
            raise serializers.ValidationError({
                "password": "Passwords do not match."
            })
        return data


class ProductSerializer(serializers.ModelSerializer):
    sizes = ProductSizeSerializer(many=True, read_only=True)
    category_name = serializers.CharField(
        source='category.get_name_display',
        read_only=True
    )

    ingredients_list = serializers.SerializerMethodField()

    class Meta:
        model = Product
        fields = [
            'id',
            'name',
            'description',
            'ingredients',
            'ingredients_list',
            'image',
            'category',
            'category_name',
            'sizes',
            'sold_count',
            'created_at'
        ]

    @extend_schema_field(serializers.ListField(child=serializers.CharField()))
    def get_ingredients_list(self, obj):
        return obj.get_ingredients_list()

class ProductDetailSerializer(ProductSerializer):
    class Meta:
        model = Product
        fields = '__all__'


# Cart Serializers
class CartItemSerializer(serializers.ModelSerializer):
    product_name = serializers.CharField(source='product.name', read_only=True)
    product_image = serializers.ImageField(source='product.image', read_only=True)
    size_display = serializers.CharField(source='size.get_size_display', read_only=True)
    price = serializers.DecimalField(source='size.price', max_digits=8, decimal_places=2, read_only=True)
    total_price = serializers.SerializerMethodField()
    
    class Meta:
        model = CartItem
        fields = ['id', 'product', 'product_name', 'product_image', 'size', 'size_display', 
                  'quantity', 'price', 'total_price']
    
    def get_total_price(self, obj):
        return obj.size.price * obj.quantity


class CartSerializer(serializers.ModelSerializer):
    items = CartItemSerializer(many=True, read_only=True)
    total_price = serializers.SerializerMethodField()
    
    class Meta:
        model = Cart
        fields = ['id', 'user', 'items', 'total_price', 'updated_at']
    
    def get_total_price(self, obj):
        return sum(item.size.price * item.quantity for item in obj.items.all())


# Order Serializers
class OrderItemSerializer(serializers.ModelSerializer):
    product_name = serializers.CharField(source='product.name', read_only=True)
    size_display = serializers.CharField(source='size.get_size_display', read_only=True)
    
    class Meta:
        model = OrderItem
        fields = ['id', 'product', 'product_name', 'size', 'size_display', 'quantity', 'price_at_order']


class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True, read_only=True)
    user_name = serializers.SerializerMethodField()
    status_display = serializers.CharField(source='get_status_display', read_only=True)
    
    class Meta:
        model = Order
        fields = ['id', 'user', 'user_name', 'address', 'status', 'status_display', 
                  'items', 'total_price', 'created_at', 'updated_at']
    
    def get_user_name(self, obj):
        return f"{obj.user.first_name} {obj.user.last_name}"


class OrderCreateSerializer(serializers.Serializer):
    address = serializers.CharField()

    items = OrderItemInputSerializer(
        many=True,
        help_text="List of {product_id, size_id, quantity}"
    )

    def validate_items(self, value):
        if not value or len(value) == 0:
            raise serializers.ValidationError(
                "Items must be a non-empty list."
            )
        return value


# News Serializer
class NewsSerializer(serializers.ModelSerializer):
    class Meta:
        model = News
        fields = ['id', 'title', 'description', 'image_1', 'image_2', 'created_at']


# Hero Serializer
class HeroSerializer(serializers.ModelSerializer):
    class Meta:
        model = Hero
        fields = ['id', 'title', 'description', 'image', 'video', 'created_at']


# AboutUs Serializer
class AboutUsSerializer(serializers.ModelSerializer):
    class Meta:
        model = AboutUs
        fields = ['id', 'title', 'description', 'image', 'updated_at']


class SocialMediaSerializer(serializers.ModelSerializer):
    class Meta:
        model = SocialMedia
        fields = ["id", "name", "icon", "url", "created_at"]
