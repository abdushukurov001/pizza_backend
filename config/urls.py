from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    RegisterView, LoginView, SocialMediaViewSet, VerifyOTPView, ForgotPasswordView, ResetPasswordView,
    HeroViewSet, CategoryViewSet, ProductViewSet, NewsViewSet, AboutUsViewSet,
    CartViewSet, OrderViewSet
)

router = DefaultRouter()
router.register(r'heroes', HeroViewSet)
router.register(r'categories', CategoryViewSet)
router.register(r'products', ProductViewSet)
router.register(r'news', NewsViewSet)
router.register(r'about-us', AboutUsViewSet)
router.register(r'cart', CartViewSet, basename='cart')
router.register(r'orders', OrderViewSet, basename='order')
router.register("social-media", SocialMediaViewSet, basename="social-media")

urlpatterns = [
    # Authentication
    path('auth/register/', RegisterView.as_view(), name='register'),
    path('auth/login/', LoginView.as_view(), name='login'),
    path('auth/verify-otp/', VerifyOTPView.as_view(), name='verify-otp'),
    path('auth/forgot-password/', ForgotPasswordView.as_view(), name='forgot-password'),
    path('auth/reset-password/', ResetPasswordView.as_view(), name='reset-password'),
    
    # API Routes
    path('', include(router.urls)),
]
