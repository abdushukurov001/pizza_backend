from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.utils.html import format_html
from .models import (
    CustomUser, OTP, Hero, Category, Product, ProductSize, News, AboutUs,
    Cart, CartItem, Order, OrderItem, SocialMedia
)

# Customize admin site
admin.site.site_header = "🍕 Pizza Delivery Admin Panel"
admin.site.site_title = "Pizza Delivery | Admin"
admin.site.index_title = "Welcome to Pizza Delivery Management System"

# Custom CSS for enhanced admin appearance
class CustomAdminCSS:
    class Media:
        css = {
            'all': ('admin/css/admin_custom.css',)
        }


# Custom User Admin
@admin.register(CustomUser)
class CustomUserAdmin(BaseUserAdmin):
    fieldsets = BaseUserAdmin.fieldsets + (
        ('Custom Fields', {'fields': ('phone_number',)}),
    )
    list_display = ('id', 'first_name', 'last_name', 'email', 'phone_number', 'is_active', 'date_joined')
    list_filter = ('is_active', 'is_staff', 'date_joined')
    search_fields = ('first_name', 'last_name', 'email', 'phone_number')
    ordering = ('-date_joined',)


# OTP Admin
@admin.register(OTP)
class OTPAdmin(admin.ModelAdmin):
    list_display = ('id', 'phone_number', 'otp_code', 'is_used_display', 'expires_at', 'created_at')
    list_filter = ('is_used', 'created_at')
    search_fields = ('phone_number', 'otp_code')
    readonly_fields = ('created_at', 'otp_code')
    
    def is_used_display(self, obj):
        if obj.is_used:
            return format_html('<span style="color: green;">✓ Used</span>')
        return format_html('<span style="color: red;">✗ Unused</span>')
    is_used_display.short_description = 'Status'


@admin.register(SocialMedia)
class SocialMediaAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "url", "created_at")
    search_fields = ("name", "url")
    ordering = ("-created_at",)

# Hero Admin
@admin.register(Hero)
class HeroAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('title', 'description')
    readonly_fields = ('created_at', 'updated_at')
    fieldsets = (
        ('Content', {
            'fields': ('title', 'description', 'image', 'video')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


# Category Admin
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'get_name_display', 'description')
    list_filter = ('name',)
    search_fields = ('name',)


# Product Size Admin
@admin.register(ProductSize)
class ProductSizeAdmin(admin.ModelAdmin):
    list_display = ('id', 'get_size_display', 'price')
    list_filter = ('size',)


# Product Admin
class ProductSizeInline(admin.TabularInline):
    model = Product.sizes.through
    extra = 1


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'category', 'sold_count', 'created_at')
    list_filter = ('category', 'created_at')
    search_fields = ('name', 'description', 'ingredients')
    filter_horizontal = ('sizes',)
    readonly_fields = ('created_at', 'updated_at', 'sold_count')
    fieldsets = (
        ('Product Info', {
            'fields': ('name', 'description', 'ingredients', 'image', 'category')
        }),
        ('Sizes & Pricing', {
            'fields': ('sizes',)
        }),
        ('Stats', {
            'fields': ('sold_count', 'created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


# News Admin
@admin.register(News)
class NewsAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('title', 'description')
    readonly_fields = ('created_at', 'updated_at')
    fieldsets = (
        ('Content', {
            'fields': ('title', 'description', 'image_1', 'image_2')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


# About Us Admin
@admin.register(AboutUs)
class AboutUsAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'updated_at')
    search_fields = ('title', 'description')
    readonly_fields = ('updated_at',)
    fieldsets = (
        ('Content', {
            'fields': ('title', 'description', 'image')
        }),
        ('Timestamps', {
            'fields': ('updated_at',),
            'classes': ('collapse',)
        }),
    )


# Cart Admin
@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'created_at', 'updated_at')
    list_filter = ('created_at', 'updated_at')
    search_fields = ('user__first_name', 'user__last_name', 'user__email')
    readonly_fields = ('created_at', 'updated_at')


# Cart Item Inline
class CartItemInline(admin.TabularInline):
    model = CartItem
    extra = 0
    fields = ('product', 'size', 'quantity')


# Cart Admin with Inline Items
@admin.register(CartItem)
class CartItemAdmin(admin.ModelAdmin):
    list_display = ('id', 'cart', 'product', 'size', 'quantity', 'created_at')
    list_filter = ('cart__user', 'product', 'created_at')
    search_fields = ('product__name', 'cart__user__first_name', 'cart__user__last_name')
    readonly_fields = ('created_at',)


# Order Item Inline
class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    fields = ('product', 'size', 'quantity', 'price_at_order')


# Order Admin
@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'get_user_name', 'get_phone', 'status', 'total_price', 'created_at')
    list_filter = ('status', 'created_at')
    search_fields = ('user__first_name', 'user__last_name', 'user__email', 'user__phone_number', 'address')
    readonly_fields = ('created_at', 'updated_at', 'user')
    inlines = [OrderItemInline]
    fieldsets = (
        ('Customer Info', {
            'fields': ('user', 'get_phone_display', 'address')
        }),
        ('Order Status', {
            'fields': ('status', 'total_price')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    def get_user_name(self, obj):
        return f"{obj.user.first_name} {obj.user.last_name}"
    get_user_name.short_description = 'Customer Name'
    
    def get_phone(self, obj):
        return obj.user.phone_number
    get_phone.short_description = 'Phone Number'
    
    def get_phone_display(self, obj):
        return obj.user.phone_number
    get_phone_display.short_description = 'Phone Number'


# Order Item Admin
@admin.register(OrderItem)
class OrderItemAdmin(admin.ModelAdmin):
    list_display = ('id', 'order', 'product', 'size', 'quantity', 'price_at_order')
    list_filter = ('order__created_at', 'product')
    search_fields = ('product__name', 'order__user__first_name', 'order__user__last_name')
    readonly_fields = ('price_at_order',)
