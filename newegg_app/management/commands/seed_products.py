
"""
seed_products.py

PLACE THIS FILE IN:
newegg_app/management/commands/seed_products.py

NOTE:
This is a TEMPLATE that demonstrates the management command structure.
Replace PRODUCT_NAMES with as many names as you like (200+).
Each execution ADDS new products only. Existing products are never deleted.
"""

import random
from decimal import Decimal
from django.core.management.base import BaseCommand
from django.utils.text import slugify

from newegg_app.warehouse_store_model import (
    WarehouseCategory,
    WarehouseProduct,
)

PRODUCT_NAMES = [
    "Apple iPhone 17 Pro Max",
    "Samsung Galaxy S25 Ultra",
    "Google Pixel 10 Pro",
    "OnePlus 14",
    "Nothing Phone 4",
    "Xiaomi Redmi Note 15 Pro",
    "MacBook Air M5",
    "Dell XPS 15 OLED",
    "Lenovo Legion Pro 7",
    "ASUS ROG Strix G18",
    "Apple Watch Ultra 3",
    "Sony WH-1000XM6",
    "Canon EOS R8",
    "Nintendo Switch OLED",
    "PlayStation 5 Slim",
    "Xbox Series X",
    "LG OLED Smart TV",
    "Air Fryer XL",
    "Executive Office Chair",
    "Premium Backpack",
]

LOREM = (
    "Premium quality product with excellent build quality, "
    "modern design and reliable performance."
)

class Command(BaseCommand):
    help = "Add new warehouse products without deleting existing ones."

    def handle(self, *args, **kwargs):
        categories = list(WarehouseCategory.objects.all())

        if not categories:
            defaults = [
                "Appliances","Bag","Beauty","Camera","Cap","Clothing",
                "Computer","Dogs","Electronics","Food","Gaming",
                "Home & Office","Jewelry","Laptop","Perfume",
                "Phone","Sneakers","Sporting Goods","Tablet","Watch"
            ]
            for name in defaults:
                categories.append(WarehouseCategory.objects.create(name=name))

        created = 0

        for i in range(200):
            base = PRODUCT_NAMES[i % len(PRODUCT_NAMES)]
            name = f"{base} #{WarehouseProduct.objects.count()+1}"
            slug = slugify(name)

            while WarehouseProduct.objects.filter(slug=slug).exists():
                slug = f"{slug}-{random.randint(1000,9999)}"

            price = Decimal(random.randint(50, 5000))
            old_price = price + Decimal(random.randint(10, 500))

            WarehouseProduct.objects.create(
                category=random.choice(categories),
                name=name,
                slug=slug,
                description=LOREM,
                price=price,
                old_price=old_price,
                estimated_profit=Decimal(random.randint(10,300)),
                estimated_shipping_fee=Decimal(random.randint(5,50)),
                estimated_processing_fee=Decimal(random.randint(1,20)),
                rating=Decimal(str(round(random.uniform(3.5,5.0),1))),
                rating_count=random.randint(0,500),
                warehouse_stock=random.randint(5,300),
                import_count=random.randint(0,100),
                order_count=random.randint(0,100),
                is_active=True,
                is_featured=random.choice([True, False]),
            )
            created += 1

        self.stdout.write(
            self.style.SUCCESS(f"Added {created} new products successfully.")
        )
