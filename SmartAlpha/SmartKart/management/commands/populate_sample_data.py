from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from SmartKart.models import Category, Product, ProductImage
from decimal import Decimal

class Command(BaseCommand):
    help = 'Populate the database with sample categories and products'

    def handle(self, *args, **options):
        self.stdout.write('Creating sample data...')

        # Create categories
        categories_data = [
            {
                'name': 'Accessories',
                'slug': 'accessories',
                'description': 'Finish every look with timeless pieces that work for daily wear.'
            },
            {
                'name': 'Apparel',
                'slug': 'apparel',
                'description': 'Elevated essentials tailored for comfort, fit, and durability.'
            },
            {
                'name': 'Fabrics',
                'slug': 'fabrics',
                'description': 'Premium textiles in seasonal colors and breathable weaves.'
            },
            {
                'name': 'Footwear',
                'slug': 'footwear',
                'description': 'Crafted for long days—comfort without compromising style.'
            },
            {
                'name': 'Home Textiles',
                'slug': 'home-textiles',
                'description': 'Soft, enduring fabrics for everyday living.'
            },
            {
                'name': 'Sustainable',
                'slug': 'sustainable',
                'description': 'Thoughtfully sourced materials with lighter impact.'
            }
        ]

        categories = {}
        for cat_data in categories_data:
            category, created = Category.objects.get_or_create(
                slug=cat_data['slug'],
                defaults=cat_data
            )
            categories[cat_data['slug']] = category
            if created:
                self.stdout.write(f'Created category: {category.name}')

        # Create sample products
        products_data = [
            {
                'name': 'Classic Cotton T-Shirt',
                'slug': 'classic-cotton-tshirt',
                'category': categories['apparel'],
                'description': 'A comfortable and versatile cotton t-shirt perfect for everyday wear.',
                'website_description': 'Premium cotton comfort with perfect fit for daily wear.',
                'price': Decimal('29.99'),
                'size': 'M',
                'color': 'white',
                'fabric': 'cotton',
                'stock_quantity': 50,
                'is_featured': True
            },
            {
                'name': 'Linen Summer Dress',
                'slug': 'linen-summer-dress',
                'category': categories['apparel'],
                'description': 'A breathable linen dress perfect for warm summer days.',
                'website_description': 'Breathable linen dress with elegant summer styling.',
                'price': Decimal('89.99'),
                'size': 'S',
                'color': 'blue',
                'fabric': 'linen',
                'stock_quantity': 25,
                'is_featured': True
            },
            {
                'name': 'Silk Scarf',
                'slug': 'silk-scarf',
                'category': categories['accessories'],
                'description': 'A luxurious silk scarf that adds elegance to any outfit.',
                'website_description': 'Luxurious silk scarf for elegant accessorizing.',
                'price': Decimal('45.99'),
                'color': 'purple',
                'fabric': 'silk',
                'stock_quantity': 30,
                'is_featured': True
            },
            {
                'name': 'Leather Brogues',
                'slug': 'leather-brogues',
                'category': categories['footwear'],
                'description': 'Classic leather brogues with superior craftsmanship.',
                'website_description': 'Classic leather brogues with superior craftsmanship.',
                'price': Decimal('129.99'),
                'size': 'L',
                'color': 'brown',
                'fabric': 'leather',
                'stock_quantity': 15,
                'is_featured': True
            },
            {
                'name': 'Organic Cotton Fabric',
                'slug': 'organic-cotton-fabric',
                'category': categories['fabrics'],
                'description': 'High-quality organic cotton fabric for sustainable fashion.',
                'website_description': 'Sustainable organic cotton fabric for eco-friendly projects.',
                'price': Decimal('12.99'),
                'color': 'white',
                'fabric': 'cotton',
                'stock_quantity': 100,
                'is_featured': False
            },
            {
                'name': 'Wool Winter Coat',
                'slug': 'wool-winter-coat',
                'category': categories['apparel'],
                'description': 'A warm and stylish wool coat for cold weather.',
                'website_description': 'Warm wool coat with timeless winter styling.',
                'price': Decimal('199.99'),
                'sale_price': Decimal('159.99'),
                'size': 'L',
                'color': 'black',
                'fabric': 'wool',
                'stock_quantity': 20,
                'is_featured': True
            },
            {
                'name': 'Cotton Bedding Set',
                'slug': 'cotton-bedding-set',
                'category': categories['home-textiles'],
                'description': 'Soft and comfortable cotton bedding for a good night\'s sleep.',
                'website_description': 'Soft cotton bedding for ultimate comfort.',
                'price': Decimal('79.99'),
                'color': 'white',
                'fabric': 'cotton',
                'stock_quantity': 40,
                'is_featured': False
            },
            {
                'name': 'Recycled Denim Jacket',
                'slug': 'recycled-denim-jacket',
                'category': categories['sustainable'],
                'description': 'Eco-friendly denim jacket made from recycled materials.',
                'website_description': 'Sustainable denim jacket from recycled materials.',
                'price': Decimal('95.99'),
                'size': 'M',
                'color': 'blue',
                'fabric': 'denim',
                'stock_quantity': 35,
                'is_featured': True
            }
        ]

        for product_data in products_data:
            product, created = Product.objects.get_or_create(
                slug=product_data['slug'],
                defaults=product_data
            )
            if created:
                self.stdout.write(f'Created product: {product.name}')

        self.stdout.write(
            self.style.SUCCESS('Successfully created sample data!')
        )
