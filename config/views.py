from rest_framework import viewsets, status, generics, filters, permissions
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework_simplejwt.tokens import RefreshToken
from django.utils import timezone
from datetime import timedelta
from django.db.models import Q
import random
from drf_spectacular.utils import extend_schema
from drf_spectacular.utils import extend_schema, OpenApiParameter
from drf_spectacular.types import OpenApiTypes
from drf_spectacular.utils import OpenApiExample




from .models import (
    CustomUser, OTP, Hero, Category, Product, ProductSize, News, AboutUs,
    Cart, CartItem, Order, OrderItem, SocialMedia
)
from .serializers import (
    CartClearSerializer, CartRemoveItemSerializer, CartUpdateItemSerializer, CustomUserSerializer, ForgotPasswordSerializer, RegisterSerializer, LoginSerializer, OTPSerializer,
    HeroSerializer, CategorySerializer, ProductSerializer, ProductDetailSerializer,
    NewsSerializer, AboutUsSerializer, CartSerializer, CartItemSerializer,
    OrderSerializer, OrderCreateSerializer, ResetPasswordSerializer, SocialMediaSerializer
)
from config import serializers
from .telegram_bot import telegram_bot


# Authentication Views
class RegisterView(generics.CreateAPIView):
    queryset = CustomUser.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [AllowAny]
    
    def perform_create(self, serializer):
        user = serializer.save()
        # Generate and send OTP via Telegram Bot
        otp_code = str(random.randint(100000, 999999))
        expires_at = timezone.now() + timedelta(minutes=10)
        
        OTP.objects.create(
            user=user,
            otp_code=otp_code,
            phone_number=user.phone_number,
            expires_at=expires_at
        )
        # Send OTP via Telegram Bot
        telegram_bot.send_otp(user.phone_number, otp_code)
        return user


class LoginView(generics.GenericAPIView):
    serializer_class = LoginSerializer
    permission_classes = [AllowAny]
    
    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.validated_data['user']
        
        refresh = RefreshToken.for_user(user)
        
        # Create or get cart for user
        Cart.objects.get_or_create(user=user)
        
        return Response({
            'user': CustomUserSerializer(user).data,
            'refresh': str(refresh),
            'access': str(refresh.access_token),
        }, status=status.HTTP_200_OK)


class VerifyOTPView(generics.GenericAPIView):
    serializer_class = OTPSerializer
    permission_classes = [AllowAny]
    
    def post(self, request, *args, **kwargs):
        otp_code = request.data.get('otp_code')
        phone_number = request.data.get('phone_number')
        
        try:
            otp = OTP.objects.get(
                otp_code=otp_code,
                phone_number=phone_number,
                is_used=False
            )
            
            if timezone.now() > otp.expires_at:
                return Response(
                    {"detail": "OTP has expired."},
                    status=status.HTTP_400_BAD_REQUEST
                )
            
            otp.is_used = True
            otp.save()
            
            user = otp.user
            refresh = RefreshToken.for_user(user)
            
            return Response({
                'detail': 'OTP verified successfully.',
                'user': CustomUserSerializer(user).data,
                'refresh': str(refresh),
                'access': str(refresh.access_token),
            }, status=status.HTTP_200_OK)
        
        except OTP.DoesNotExist:
            return Response(
                {"detail": "Invalid OTP."},
                status=status.HTTP_400_BAD_REQUEST
            )


class ForgotPasswordView(generics.GenericAPIView):
    permission_classes = [AllowAny]
    serializer_class = ForgotPasswordSerializer

    @extend_schema(
    request=ForgotPasswordSerializer,
    responses={200: {"type": "object", "properties": {
        "detail": {"type": "string"}
    }}}
)
    def post(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        phone_number = serializer.validated_data['phone_number']
        
        try:
            user = CustomUser.objects.get(phone_number=phone_number)

            otp_code = str(random.randint(100000, 999999))
            expires_at = timezone.now() + timedelta(minutes=10)

            OTP.objects.update_or_create(
                user=user,
                defaults={
                    'otp_code': otp_code,
                    'phone_number': phone_number,
                    'expires_at': expires_at,
                    'is_used': False
                }
            )
            
            # Send OTP via Telegram Bot
            telegram_bot.send_otp(phone_number, otp_code)

            return Response(
                {"detail": "OTP sent to your phone."},
                status=status.HTTP_200_OK
            )

        except CustomUser.DoesNotExist:
            return Response(
                {"detail": "User not found."},
                status=status.HTTP_404_NOT_FOUND
            )

class ResetPasswordView(generics.GenericAPIView):
    permission_classes = [AllowAny]
    serializer_class = ResetPasswordSerializer

    @extend_schema(
        request=ResetPasswordSerializer,
        responses={200: {"type": "object", "properties": {
            "detail": {"type": "string"}
        }}}
    )
    def post(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        phone_number = serializer.validated_data["phone_number"]
        otp_code = serializer.validated_data["otp_code"]
        new_password = serializer.validated_data["new_password"]

        try:
            otp = OTP.objects.get(
                otp_code=otp_code,
                phone_number=phone_number,
                is_used=False
            )

            if timezone.now() > otp.expires_at:
                return Response(
                    {"detail": "OTP has expired."},
                    status=status.HTTP_400_BAD_REQUEST
                )

            user = otp.user
            user.set_password(new_password)
            user.save()

            otp.is_used = True
            otp.save()

            return Response(
                {"detail": "Password reset successfully."},
                status=status.HTTP_200_OK
            )

        except OTP.DoesNotExist:
            return Response(
                {"detail": "Invalid OTP."},
                status=status.HTTP_400_BAD_REQUEST
            )

# Hero View
class HeroViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Hero.objects.all()
    serializer_class = HeroSerializer
    permission_classes = [AllowAny]
    pagination_class = None


# Category View
class CategoryViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [AllowAny]
    pagination_class = None


# Product Views
@extend_schema(
    parameters=[
        OpenApiParameter(
            name='category_id',
            type=OpenApiTypes.INT,
            description='Filter by category id'
        ),
        OpenApiParameter(
            name='category',
            type=OpenApiTypes.STR,
            description='Filter by category key (meat, mushroom, sea, vegetarian)'
        ),
        OpenApiParameter(
            name='ordering',
            type=OpenApiTypes.STR,
            description='Order by created_at / sold_count / category__name'
        ),
        OpenApiParameter(
            name='search',
            type=OpenApiTypes.STR,
            description='Search in name / description / ingredients'
        ),
    ]
)
class ProductViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Product.objects.all()
    permission_classes = [AllowAny]

    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name', 'description', 'ingredients']

    ordering_fields = [
        'created_at',
        'sold_count',
        'category__name',
    ]

    ordering = ['-created_at']

    def get_serializer_class(self):
        return ProductDetailSerializer if self.action == 'retrieve' else ProductSerializer

    def get_queryset(self):
        queryset = Product.objects.all()

        category_id = self.request.query_params.get('category_id')
        category = self.request.query_params.get('category')

        if category_id:
            queryset = queryset.filter(category__id=category_id)

        elif category:
            queryset = queryset.filter(category__name=category)

        return queryset

# News Views
class NewsViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = News.objects.all()
    serializer_class = NewsSerializer
    permission_classes = [AllowAny]
    ordering_fields = ['created_at']
    ordering = ['-created_at']


# About Us Views
class AboutUsViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = AboutUs.objects.all()
    serializer_class = AboutUsSerializer
    permission_classes = [AllowAny]
    pagination_class = None


# Cart Views
class CartViewSet(viewsets.ViewSet):
    permission_classes = [IsAuthenticated]

    @extend_schema(responses=CartSerializer)
    def list(self, request):
        """Get user's cart"""

        cart, _ = Cart.objects.get_or_create(user=request.user)

        serializer = CartSerializer(
            cart,
            context={"request": request}
        )

        return Response(serializer.data)

    @extend_schema(
        request=CartItemSerializer,
        responses=CartSerializer
    )
    @action(detail=False, methods=['post'])
    def add_item(self, request):
        """Add item to cart"""

        cart, _ = Cart.objects.get_or_create(user=request.user)

        product_id = request.data.get('product')
        size_id = request.data.get('size')
        quantity = int(request.data.get('quantity', 1))

        try:
            product = Product.objects.get(id=product_id)
            size = ProductSize.objects.get(id=size_id)

            cart_item, created = CartItem.objects.get_or_create(
                cart=cart,
                product=product,
                size=size,
                defaults={'quantity': quantity}
            )

            if not created:
                cart_item.quantity += quantity
                cart_item.save()

            serializer = CartSerializer(
                cart,
                context={"request": request}
            )

            return Response(serializer.data, status=status.HTTP_201_CREATED)

        except (Product.DoesNotExist, ProductSize.DoesNotExist):
            return Response(
                {"detail": "Product or size not found."},
                status=status.HTTP_404_NOT_FOUND
            )

    @extend_schema(
        request=CartRemoveItemSerializer,
        responses=CartSerializer
    )
    @action(detail=False, methods=['post'])
    def remove_item(self, request):
        """Remove item from cart"""

        cart = Cart.objects.get(user=request.user)
        item_id = request.data.get("item_id")

        try:
            CartItem.objects.get(id=item_id, cart=cart).delete()

            serializer = CartSerializer(
                cart,
                context={"request": request}
            )

            return Response(serializer.data)

        except CartItem.DoesNotExist:
            return Response(
                {"detail": "Cart item not found."},
                status=status.HTTP_404_NOT_FOUND
            )

    @extend_schema(
        request=CartUpdateItemSerializer,
        responses=CartSerializer
    )
    @action(detail=False, methods=['post'])
    def update_item(self, request):
        """Update cart item quantity"""

        cart = Cart.objects.get(user=request.user)

        item_id = request.data.get("item_id")
        quantity = int(request.data.get("quantity", 1))

        try:
            cart_item = CartItem.objects.get(id=item_id, cart=cart)

            if quantity <= 0:
                cart_item.delete()
            else:
                cart_item.quantity = quantity
                cart_item.save()

            serializer = CartSerializer(
                cart,
                context={"request": request}
            )

            return Response(serializer.data)

        except CartItem.DoesNotExist:
            return Response(
                {"detail": "Cart item not found."},
                status=status.HTTP_404_NOT_FOUND
            )

    @extend_schema(
        request=CartClearSerializer,
        responses=CartSerializer
    )
    @action(detail=False, methods=['post'])
    def clear(self, request):
        """Clear all items from cart"""

        cart = Cart.objects.get(user=request.user)
        cart.items.all().delete()

        serializer = CartSerializer(
            cart,
            context={"request": request}
        )

        return Response(serializer.data)



# Order Views
class OrderViewSet(viewsets.ViewSet):
    permission_classes = [IsAuthenticated]
    
    @extend_schema(
        responses=OrderSerializer
    )
    def list(self, request):
        """Get user's orders"""
        orders = Order.objects.filter(user=request.user)
        serializer = OrderSerializer(orders, many=True)
        return Response(serializer.data)
    
    @extend_schema(
        responses=OrderSerializer
    )
    def retrieve(self, request, pk=None):
        """Get order details"""
        try:
            order = Order.objects.get(id=pk, user=request.user)
            serializer = OrderSerializer(order)
            return Response(serializer.data)
        except Order.DoesNotExist:
            return Response(
                {"detail": "Order not found."},
                status=status.HTTP_404_NOT_FOUND
            )
        
    @extend_schema(
        request=OrderCreateSerializer,
        responses=OrderSerializer
    )

    @extend_schema(
    request=OrderCreateSerializer,
    responses=OrderSerializer,
    examples=[
        OpenApiExample(
            'Order create example',
            value={
                "address": " your address",
                "items": [
                    {
                        "product_id": 1,
                        "size_id": 1,
                        "quantity": 1
                    }
                 ]
            }
        )
    ]
   )

    
    def create(self, request):
        """Create new order from cart"""
        serializer = OrderCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        
        address = serializer.validated_data['address']
        items_data = serializer.validated_data['items']
        
        try:
            # Create order
            order = Order.objects.create(user=request.user, address=address)
            total_price = 0
            
            # Create order items
            for item in items_data:
                product = Product.objects.get(id=item['product_id'])
                size = ProductSize.objects.get(id=item['size_id'])
                quantity = item['quantity']
                price_at_order = size.price
                
                OrderItem.objects.create(
                    order=order,
                    product=product,
                    size=size,
                    quantity=quantity,
                    price_at_order=price_at_order
                )
                
                # Update sold count
                product.sold_count += quantity
                product.save()
                
                total_price += price_at_order * quantity
            
            order.total_price = total_price
            order.save()
            
            # Send order notification via Telegram Bot
            telegram_bot.send_order_notification(order)
            
            # Clear cart
            cart = Cart.objects.get(user=request.user)
            cart.items.all().delete()
            
            response_serializer = OrderSerializer(order)
            return Response(response_serializer.data, status=status.HTTP_201_CREATED)
        
        except (Product.DoesNotExist, ProductSize.DoesNotExist) as e:
            order.delete() 
            return Response(
                {"detail": f"Error: {str(e)}"},
                status=status.HTTP_400_BAD_REQUEST
            )


class SocialMediaViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = SocialMedia.objects.all()
    serializer_class = SocialMediaSerializer
    permission_classes = [permissions.AllowAny]