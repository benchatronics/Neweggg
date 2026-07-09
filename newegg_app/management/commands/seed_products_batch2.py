
import random
from decimal import Decimal
from django.core.management.base import BaseCommand
from django.utils.text import slugify
from newegg_app.warehouse_store_model import WarehouseCategory, WarehouseProduct

PRODUCT_NAMES = ['Bosch Dishwasher Series 8', 'Dyson V15 Detect Vacuum', 'KitchenAid Stand Mixer', 'Ninja Dual Air Fryer', 'Philips Espresso Machine', 'Hisense Chest Freezer', 'Haier Washing Machine 12kg', 'Panasonic Microwave Oven', 'Midea Water Dispenser', 'Whirlpool Refrigerator', 'Oak Dining Table', 'Ergonomic Mesh Office Chair', 'Bookshelf 5-Tier', 'Queen Bed Frame', 'Memory Foam Mattress', 'Camping Tent 4-Person', 'Mountain Bike Pro', 'Fishing Rod Carbon', 'Treadmill X500', 'Adjustable Dumbbell Set', 'Yoga Block Set', 'Wilson Tennis Racket', 'Travel Suitcase 28in', 'Leather Messenger Bag', 'School Backpack Deluxe', 'Diamond Stud Earrings', 'Sterling Silver Ring', 'Pearl Necklace', 'Luxury Sunglasses', 'Silk Scarf', "Men's Formal Suit", "Women's Evening Gown", 'Running Shorts', 'Winter Jacket', 'Leather Boots', 'Chef Knife Set', 'Cookware Set 12pc', 'Smart Ceiling Fan', 'LED Desk Lamp', 'Baby Stroller Premium']

DESCRIPTION = "High-quality product designed for durability, performance and everyday use."

class Command(BaseCommand):
    help = "Seed 200 additional warehouse products."

    def handle(self,*args,**kwargs):
        categories=list(WarehouseCategory.objects.all())
        if not categories:
            self.stdout.write(self.style.ERROR("Create categories first."))
            return

        created=0
        for i in range(200):
            base=PRODUCT_NAMES[i % len(PRODUCT_NAMES)]
            unique=random.randint(10000,99999)
            name=f"{base} {unique}"
            slug=slugify(name)
            while WarehouseProduct.objects.filter(slug=slug).exists():
                slug=f"{slug}-{random.randint(100,999)}"

            price=Decimal(random.randint(80,8000))
            WarehouseProduct.objects.create(
                category=random.choice(categories),
                name=name,
                slug=slug,
                description=DESCRIPTION,
                price=price,
                old_price=price+Decimal(random.randint(20,1200)),
                estimated_profit=Decimal(random.randint(20,700)),
                estimated_shipping_fee=Decimal(random.randint(5,120)),
                estimated_processing_fee=Decimal(random.randint(2,35)),
                rating=Decimal(str(round(random.uniform(3.8,5.0),1))),
                rating_count=random.randint(5,2000),
                warehouse_stock=random.randint(10,500),
                import_count=random.randint(0,300),
                order_count=random.randint(0,250),
                is_active=True,
                is_featured=random.choice([True,False]),
            )
            created+=1

        self.stdout.write(self.style.SUCCESS(f"Added {created} new products."))
