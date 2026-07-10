
import random
from decimal import Decimal
from django.core.management.base import BaseCommand
from newegg_app.warehouse_store_model import WarehouseCategory, WarehouseProduct

PRODUCTS = [
    {"category":"Clothing","name":"Men's Cotton Polo Shirt","price":39.99},
    {"category":"Clothing","name":"Women's Slim Fit Jeans","price":59.99},
    {"category":"Clothing","name":"Men's Business Suit","price":249.99},
    {"category":"Clothing","name":"Women's Floral Maxi Dress","price":79.99},
    {"category":"Clothing","name":"Unisex Hooded Sweatshirt","price":54.99},

    {"category":"Sneakers","name":"Nike Air Zoom Pegasus 41","price":140.00},
    {"category":"Sneakers","name":"Adidas Ultraboost Light","price":190.00},
    {"category":"Sneakers","name":"Puma RS-X Heritage","price":110.00},
    {"category":"Sneakers","name":"New Balance 990v6","price":200.00},

    {"category":"Bag","name":"Leather Laptop Backpack","price":99.99},
    {"category":"Bag","name":"Women's Designer Handbag","price":149.99},
    {"category":"Bag","name":"Travel Duffel Bag","price":79.99},

    {"category":"Beauty","name":"Vitamin C Brightening Serum","price":24.99},
    {"category":"Beauty","name":"Hydrating Face Moisturizer","price":19.99},
    {"category":"Beauty","name":"Matte Liquid Lipstick Set","price":34.99},
    {"category":"Beauty","name":"Gentle Facial Cleanser","price":18.99},

    {"category":"Perfume","name":"Dior Sauvage Eau de Parfum 100ml","price":145.00},
    {"category":"Perfume","name":"Bleu de Chanel Parfum 100ml","price":160.00},
    {"category":"Perfume","name":"Versace Eros Flame 100ml","price":120.00},

    {"category":"Jewelry","name":"18K Gold Chain Necklace","price":599.99},
    {"category":"Jewelry","name":"Sterling Silver Bracelet","price":99.99},
    {"category":"Jewelry","name":"Diamond Stud Earrings","price":899.99},
    {"category":"Jewelry","name":"Rose Gold Engagement Ring","price":1299.99},

    {"category":"Sporting Goods","name":"Wilson Professional Football","price":39.99},
    {"category":"Sporting Goods","name":"Spalding Basketball","price":34.99},
    {"category":"Sporting Goods","name":"Bowflex Adjustable Dumbbell Set","price":349.99},
    {"category":"Sporting Goods","name":"Premium Yoga Mat","price":29.99},

    {"category":"Food","name":"Organic Honey 1kg","price":17.99},
    {"category":"Food","name":"Premium Arabica Coffee Beans 1kg","price":22.99},
    {"category":"Food","name":"Extra Virgin Olive Oil 1L","price":19.99},
    {"category":"Food","name":"Basmati Rice 5kg","price":27.99},

    {"category":"Dogs","name":"Premium Dry Dog Food 15kg","price":64.99},
    {"category":"Dogs","name":"Orthopedic Dog Bed","price":79.99},
    {"category":"Dogs","name":"Adjustable Dog Harness","price":24.99},
    {"category":"Dogs","name":"Stainless Steel Dog Bowl Set","price":17.99},
    {"category":"Dogs","name":"Interactive Dog Chew Toy","price":14.99},

    {"category":"Cap","name":"Classic Baseball Cap","price":19.99},
    {"category":"Cap","name":"Snapback Street Cap","price":24.99},
    {"category":"Cap","name":"Sports Running Cap","price":18.99},
    {"category":"Cap","name":"Outdoor Sun Protection Cap","price":21.99},

    {"category":"Home & Office","name":"Executive Filing Cabinet","price":249.99},
    {"category":"Home & Office","name":"LED Study Desk Lamp","price":44.99},

    {"category":"Appliances","name":"Electric Rice Cooker","price":79.99},
    {"category":"Appliances","name":"Stainless Steel Electric Kettle","price":49.99},
    {"category":"Appliances","name":"Robot Vacuum Cleaner","price":399.99},

    {"category":"Computer","name":"Logitech MX Keys S Keyboard","price":109.99},
    {"category":"Computer","name":"Dell UltraSharp 27 Inch IPS Monitor","price":329.99},

    {"category":"Electronics","name":"Anker Nebula Capsule 3 Projector","price":499.99},

    {"category":"Gaming","name":"SteelSeries Arctis Nova 7 Gaming Headset","price":179.99},

    {"category":"Watch","name":"Citizen Eco-Drive Chronograph","price":375.00},
]
class Command(BaseCommand):
    help = "Seed 50 warehouse products"

    def handle(self,*args,**kwargs):
        created = 0
        for item in PRODUCTS:
            category,_ = WarehouseCategory.objects.get_or_create(
                name=item["category"]
            )

            name = item["name"]
            if WarehouseProduct.objects.filter(name=name).exists():
                continue

            price = Decimal(str(item["price"]))

            WarehouseProduct.objects.create(
                category=category,
                name=name,
                description=f"Premium {name} with excellent quality and durability.",
                price=price,
                old_price=price + Decimal(random.randint(10,100)),
                estimated_profit=(price * Decimal("0.15")).quantize(Decimal("0.01")),
                estimated_shipping_fee=Decimal(random.randint(5,30)),
                estimated_processing_fee=Decimal(random.randint(1,10)),
                rating=Decimal(str(round(random.uniform(4.0,5.0),1))),
                rating_count=random.randint(5,500),
                warehouse_stock=random.randint(10,200),
                import_count=random.randint(0,100),
                order_count=random.randint(0,50),
                is_active=True,
                is_featured=random.choice([True,False]),
                admin_note="Seed Batch 3",
            )
            created += 1

        self.stdout.write(
            self.style.SUCCESS(f"Added {created} products.")
        )
