from django.core.management.base import BaseCommand
from config.models import Category, ProductSize, Product, Hero, News, AboutUs
from django.contrib.auth import get_user_model

User = get_user_model()


class Command(BaseCommand):
    help = 'Load sample data for pizza delivery app'

    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS('Creating categories...'))
        
        # Create Categories
        categories_data = [
            ('all', 'All'),
            ('meat', 'Meat'),
            ('vegetarian', 'Vegetarian'),
            ('sea', 'Sea products'),
            ('mushroom', 'Mushroom'),
        ]
        
        categories = {}
        for name, display_name in categories_data:
            cat, created = Category.objects.get_or_create(name=name)
            categories[name] = cat
            if created:
                self.stdout.write(f'✓ Created category: {display_name}')
        
        self.stdout.write(self.style.SUCCESS('Creating sizes...'))
        
        # Create Sizes
        sizes_data = [
            ('small', 'Small', 5.99),
            ('medium', 'Medium', 7.99),
            ('large', 'Large', 9.99),
        ]
        
        sizes = {}
        for size_key, size_name, price in sizes_data:
            size, created = ProductSize.objects.get_or_create(
                size=size_key,
                defaults={'price': price}
            )
            sizes[size_key] = size
            if created:
                self.stdout.write(f'✓ Created size: {size_name} - ${price}')
        
        self.stdout.write(self.style.SUCCESS('Creating products...'))
        
        # Create Products
        products_data = [
            {
                'name': 'Margherita',
                'description': 'Classic pizza with tomato, mozzarella and fresh basil',
                'ingredients': 'Dough, Tomato sauce, Mozzarella, Basil, Olive oil',
                'category': 'all',
            },
            {
                'name': 'Pepperoni',
                'description': 'Delicious pizza topped with pepperoni slices',
                'ingredients': 'Dough, Tomato sauce, Mozzarella, Pepperoni',
                'category': 'meat',
            },
            {
                'name': 'Vegetarian Supreme',
                'description': 'Garden fresh vegetables on thin crust',
                'ingredients': 'Dough, Tomato sauce, Mozzarella, Bell peppers, Mushrooms, Onions, Olives',
                'category': 'vegetarian',
            },
            {
                'name': 'Seafood Deluxe',
                'description': 'Fresh seafood including shrimp and calamari',
                'ingredients': 'Dough, Tomato sauce, Mozzarella, Shrimp, Calamari, Garlic',
                'category': 'sea',
            },
            {
                'name': 'Mushroom Magic',
                'description': 'Loaded with various fresh mushrooms',
                'ingredients': 'Dough, Tomato sauce, Mozzarella, Portobello mushrooms, Button mushrooms, Oyster mushrooms',
                'category': 'mushroom',
            },
            {
                'name': 'Meat Lovers',
                'description': 'Every meat lovers dream pizza',
                'ingredients': 'Dough, Tomato sauce, Mozzarella, Pepperoni, Sausage, Ham, Bacon',
                'category': 'meat',
            },
            {
                'name': 'Hawaiian',
                'description': 'Sweet and savory combination with pineapple',
                'ingredients': 'Dough, Tomato sauce, Mozzarella, Ham, Pineapple, Onions',
                'category': 'meat',
            },
            {
                'name': 'Garden Veggie',
                'description': 'Colorful vegetables on fresh dough',
                'ingredients': 'Dough, Tomato sauce, Mozzarella, Tomatoes, Zucchini, Bell peppers, Onions',
                'category': 'vegetarian',
            },
        ]
        
        for prod_data in products_data:
            product, created = Product.objects.get_or_create(
                name=prod_data['name'],
                defaults={
                    'description': prod_data['description'],
                    'ingredients': prod_data['ingredients'],
                    'category': categories[prod_data['category']],
                }
            )
            
            if created:
                # Add sizes to product
                product.sizes.set([sizes['small'], sizes['medium'], sizes['large']])
                self.stdout.write(f'✓ Created product: {prod_data["name"]}')
            
            # Set some products as popular
            if product.name in ['Margherita', 'Pepperoni', 'Meat Lovers', 'Seafood Deluxe']:
                product.sold_count = 150
                product.save()
        
        self.stdout.write(self.style.SUCCESS('Creating hero sections...'))
        
        # Create Hero
        hero, created = Hero.objects.get_or_create(
            id=1,
            defaults={
                'title': 'Welcome to Pizza Palace',
                'description': 'Experience the best authentic Italian pizzas delivered to your doorstep',
            }
        )
        if created:
            self.stdout.write('✓ Created hero section')
        
        self.stdout.write(self.style.SUCCESS('Creating news...'))
        
        # Create News
        news, created = News.objects.get_or_create(
            id=1,
            defaults={
                'title': 'New Menu Items Available!',
                'description': 'We are excited to announce our new line of specialty pizzas. Try our signature creations now!',
            }
        )
        if created:
            self.stdout.write('✓ Created news article')
        
        self.stdout.write(self.style.SUCCESS('Creating about us...'))
        
        # Create About Us
        about, created = AboutUs.objects.get_or_create(
            id=1,
            defaults={
                'title': 'About Pizza Palace',
                'description': '<p>Welcome to <strong>Pizza Palace</strong>, your destination for authentic Italian pizzas.</p><p>Since 2020, we have been dedicated to serving the finest quality pizzas made with fresh, premium ingredients.</p><p>Our mission is to provide you with delicious, fresh pizzas delivered quickly to your home.</p>',
            }
        )
        if created:
            self.stdout.write('✓ Created about us page')
        
        self.stdout.write(self.style.SUCCESS('\n✓ All sample data created successfully!'))
