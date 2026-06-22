from decimal import Decimal

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand

from newegg_app.warehouse_store_model import WarehouseCategory, WarehouseProduct

User = get_user_model()


class Command(BaseCommand):
    help = "Seed warehouse categories and products"

    def handle(self, *args, **kwargs):
        admin_user = User.objects.filter(is_superuser=True).first()

        categories = [
            "Cap",
            "Laptop",
            "Watch",
            "Food",
            "Beauty",
            "Bag",
            "Phone",
        ]

        category_objects = {}

        for name in categories:
            category, created = WarehouseCategory.objects.get_or_create(
                name=name,
                defaults={"is_active": True},
            )
            category_objects[name] = category

            if created:
                self.stdout.write(self.style.SUCCESS(f"Created category: {name}"))

        products = [
            {
                "name": "Nike Cap",
                "category": "Cap",
                "description": "Comfortable premium Nike cap for daily wear.",
                "price": Decimal("440.00"),
                "old_price": None,
                "rating": Decimal("3.8"),
                "rating_count": 100,
                "warehouse_stock": 500,
            },
            {
                "name": "Mac Book pro 2020",
                "category": "Laptop",
                "description": "Apple MacBook Pro 2020 for work and productivity.",
                "price": Decimal("75.00"),
                "old_price": None,
                "rating": Decimal("2.8"),
                "rating_count": 10,
                "warehouse_stock": 250,
            },
            {
                "name": "Apple Watch",
                "category": "Watch",
                "description": "Smart Apple Watch with fitness and notification features.",
                "price": Decimal("220.00"),
                "old_price": None,
                "rating": Decimal("3.5"),
                "rating_count": 30,
                "warehouse_stock": 50,
            },
            {
                "name": "Pizza & Coca",
                "category": "Food",
                "description": "Pizza combo with Coca-Cola drink.",
                "price": Decimal("17.00"),
                "old_price": None,
                "rating": Decimal("4.1"),
                "rating_count": 60,
                "warehouse_stock": 300,
            },
            {
                "name": "Mac Book pro 2024",
                "category": "Laptop",
                "description": "Latest MacBook Pro 2024 model.",
                "price": Decimal("100.00"),
                "old_price": None,
                "rating": Decimal("3.8"),
                "rating_count": 100,
                "warehouse_stock": 120,
            },
            {
                "name": "Nike Cap Classic",
                "category": "Cap",
                "description": "Classic Nike cap with durable fabric.",
                "price": Decimal("405.00"),
                "old_price": Decimal("440.00"),
                "rating": Decimal("3.8"),
                "rating_count": 100,
                "warehouse_stock": 500,
            },
            {
                "name": "Makeup Set",
                "category": "Beauty",
                "description": "Complete beauty makeup set for daily use.",
                "price": Decimal("55.00"),
                "old_price": None,
                "rating": Decimal("3.3"),
                "rating_count": 7,
                "warehouse_stock": 200,
            },
            {
                "name": "Louis Vuitton Set",
                "category": "Bag",
                "description": "Luxury Louis Vuitton style bag set.",
                "price": Decimal("425.00"),
                "old_price": None,
                "rating": Decimal("4.5"),
                "rating_count": 10,
                "warehouse_stock": 80,
            },
            {
                "name": "Mac Book pro 2023",
                "category": "Laptop",
                "description": "MacBook Pro 2023 silver edition.",
                "price": Decimal("350.00"),
                "old_price": None,
                "rating": Decimal("2.4"),
                "rating_count": 41,
                "warehouse_stock": 90,
            },
            {
                "name": "iPhone 6 Plus",
                "category": "Phone",
                "description": "Apple iPhone 6 Plus smartphone.",
                "price": Decimal("180.00"),
                "old_price": None,
                "rating": Decimal("3.6"),
                "rating_count": 22,
                "warehouse_stock": 150,
            },
        ]

        for item in products:
            product, created = WarehouseProduct.objects.get_or_create(
                name=item["name"],
                defaults={
                    "category": category_objects[item["category"]],
                    "description": item["description"],
                    "price": item["price"],
                    "old_price": item["old_price"],
                    "rating": item["rating"],
                    "rating_count": item["rating_count"],
                    "warehouse_stock": item["warehouse_stock"],
                    "is_active": True,
                    "created_by": admin_user,
                },
            )

            if created:
                self.stdout.write(self.style.SUCCESS(f"Created product: {product.name}"))
            else:
                self.stdout.write(self.style.WARNING(f"Already exists: {product.name}"))

        self.stdout.write(self.style.SUCCESS("Warehouse seed completed."))