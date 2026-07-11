import random
from decimal import Decimal

from django.core.management.base import BaseCommand

from newegg_app.warehouse_store_model import (
    WarehouseCategory,
    WarehouseProduct,
)

ADJECTIVES = [
    "premium",
    "high-performance",
    "innovative",
    "professional-grade",
    "modern",
    "advanced",
    "reliable",
    "top-quality",
    "durable",
    "efficient",
]

FEATURES = {
    "Phone": [
        "5G connectivity",
        "AI-powered camera",
        "long-lasting battery",
        "fast charging",
        "AMOLED display",
        "high-speed processor",
        "premium design",
        "advanced security",
        "smooth multitasking",
        "crystal-clear photography",
    ],

    "Laptop": [
        "powerful performance",
        "lightweight chassis",
        "fast SSD storage",
        "long battery life",
        "vibrant display",
        "efficient cooling",
        "premium keyboard",
        "multitasking capability",
        "business productivity",
        "creative workflows",
    ],

    "Camera": [
        "professional image quality",
        "fast autofocus",
        "4K video recording",
        "low-light photography",
        "high-resolution sensor",
        "advanced stabilization",
        "creative shooting modes",
    ],

    "Gaming": [
        "ultra-low latency",
        "immersive gameplay",
        "RGB lighting",
        "competitive performance",
        "ergonomic comfort",
        "high precision",
    ],

    "Computer": [
        "high-speed performance",
        "excellent reliability",
        "efficient multitasking",
        "next-generation technology",
        "optimized productivity",
    ],

    "Electronics": [
        "energy efficiency",
        "smart functionality",
        "compact design",
        "advanced connectivity",
        "premium build quality",
    ],

    "Appliances": [
        "energy-saving operation",
        "quiet performance",
        "smart controls",
        "easy maintenance",
        "modern technology",
    ],

    "Beauty": [
        "skin nourishment",
        "hydrating formula",
        "professional skincare",
        "healthy glow",
        "daily protection",
    ],

    "Perfume": [
        "long-lasting fragrance",
        "luxurious aroma",
        "fresh citrus notes",
        "woody undertones",
        "elegant scent",
    ],

    "Jewelry": [
        "fine craftsmanship",
        "luxury finish",
        "timeless elegance",
        "premium materials",
        "beautiful detailing",
    ],

    "Clothing": [
        "comfortable fabric",
        "breathable material",
        "modern styling",
        "perfect fit",
        "all-day comfort",
    ],

    "Sneakers": [
        "responsive cushioning",
        "breathable mesh",
        "excellent grip",
        "lightweight comfort",
        "sport-inspired design",
    ],

    "Home & Office": [
        "modern appearance",
        "space-saving design",
        "durable construction",
        "practical functionality",
    ],

    "Food": [
        "premium ingredients",
        "rich flavour",
        "carefully selected quality",
        "healthy nutrition",
    ],

    "Dogs": [
        "pet comfort",
        "durable materials",
        "safe design",
        "daily convenience",
    ],

    "Watch": [
        "fitness tracking",
        "health monitoring",
        "premium craftsmanship",
        "smart connectivity",
        "long battery life",
    ],
}

# =====================================================
# ADD YOUR PRODUCTS HERE
# =====================================================

PRODUCTS = [

# ==========================
# PHONES
# ==========================

{"category":"Phone","name":"Samsung Galaxy A56 5G","price":499.99},
{"category":"Phone","name":"Apple iPhone 16 Plus 256GB","price":999.99},
{"category":"Phone","name":"Google Pixel 9a","price":499.99},
{"category":"Phone","name":"Honor Magic 7 Pro","price":1099.99},
{"category":"Phone","name":"Motorola Edge 60 Pro","price":699.99},

# ==========================
# LAPTOPS
# ==========================

{"category":"Laptop","name":"Lenovo ThinkPad X1 Carbon Gen 13","price":1899.99},
{"category":"Laptop","name":"HP EliteBook 840 G11","price":1649.99},
{"category":"Laptop","name":"ASUS Zenbook 14 OLED","price":1399.99},
{"category":"Laptop","name":"MSI Katana 17 Gaming Laptop","price":1599.99},
{"category":"Laptop","name":"Acer Swift Go 14","price":999.99},

# ==========================
# WATCH
# ==========================

{"category":"Watch","name":"Apple Watch Series 10 GPS","price":399.99},
{"category":"Watch","name":"Samsung Galaxy Watch Ultra","price":649.99},
{"category":"Watch","name":"Garmin Forerunner 965","price":599.99},
{"category":"Watch","name":"Huawei Watch GT 5 Pro","price":349.99},
{"category":"Watch","name":"Amazfit Balance Smartwatch","price":249.99},

# ==========================
# CAMERA
# ==========================

{"category":"Camera","name":"Sony ZV-E10 II","price":999.99},
{"category":"Camera","name":"Canon EOS R10","price":1099.99},
{"category":"Camera","name":"Nikon Z50 II","price":999.99},
{"category":"Camera","name":"DJI Osmo Pocket 3","price":519.99},
{"category":"Camera","name":"GoPro HERO13 Black","price":399.99},

# ==========================
# GAMING
# ==========================

{"category":"Gaming","name":"ASUS ROG Ally X","price":799.99},
{"category":"Gaming","name":"PlayStation Portal","price":199.99},
{"category":"Gaming","name":"Xbox Wireless Controller","price":59.99},
{"category":"Gaming","name":"Logitech G923 Racing Wheel","price":349.99},
{"category":"Gaming","name":"Razer Kishi Ultra","price":149.99},

# ==========================
# ELECTRONICS
# ==========================

{"category":"Electronics","name":"Anker Prime Power Bank 27650mAh","price":179.99},
{"category":"Electronics","name":"UGREEN Nexode 140W Charger","price":99.99},
{"category":"Electronics","name":"Belkin MagSafe Charger","price":49.99},
{"category":"Electronics","name":"Samsung T9 Portable SSD 2TB","price":229.99},
{"category":"Electronics","name":"SanDisk Extreme Pro SDXC 256GB","price":79.99},

# ==========================
# COMPUTER
# ==========================

{"category":"Computer","name":"Logitech MX Master 3S Mouse","price":99.99},
{"category":"Computer","name":"Keychron K8 Pro Mechanical Keyboard","price":109.99},
{"category":"Computer","name":"Dell WD22TB4 Thunderbolt Dock","price":299.99},
{"category":"Computer","name":"Samsung Odyssey G5 32 Monitor","price":329.99},
{"category":"Computer","name":"Crucial X10 Pro Portable SSD","price":169.99},

# ==========================
# HOME & OFFICE
# ==========================

{"category":"Home & Office","name":"Herman Miller Aeron Chair","price":1499.99},
{"category":"Home & Office","name":"FlexiSpot Standing Desk E7","price":499.99},
{"category":"Home & Office","name":"Brother ADS-1700W Scanner","price":299.99},
{"category":"Home & Office","name":"Philips LED Desk Lamp","price":69.99},
{"category":"Home & Office","name":"Steel Storage Cabinet","price":269.99},

# ==========================
# APPLIANCES
# ==========================

{"category":"Appliances","name":"Dyson V15 Detect Vacuum","price":749.99},
{"category":"Appliances","name":"Shark FlexStyle Hair Dryer","price":299.99},
{"category":"Appliances","name":"Breville Smart Oven Air Fryer","price":399.99},
{"category":"Appliances","name":"Instant Pot Duo 8L","price":129.99},
{"category":"Appliances","name":"Philips Air Purifier 3000i","price":349.99},


# ==========================
# PHONES
# ==========================

{"category":"Phone","name":"OnePlus 13","price":899.99},
{"category":"Phone","name":"Xiaomi 15 Ultra","price":1099.99},
{"category":"Phone","name":"OPPO Find X8 Pro","price":999.99},
{"category":"Phone","name":"Vivo X200 Pro","price":999.99},
{"category":"Phone","name":"Nothing Phone 3","price":699.99},

# ==========================
# LAPTOPS
# ==========================

{"category":"Laptop","name":"Dell Inspiron 16 Plus","price":1299.99},
{"category":"Laptop","name":"HP OMEN 16 Gaming Laptop","price":1599.99},
{"category":"Laptop","name":"Lenovo Yoga 9i","price":1799.99},
{"category":"Laptop","name":"ASUS Vivobook S15 OLED","price":1099.99},
{"category":"Laptop","name":"Microsoft Surface Laptop 7","price":1499.99},

# ==========================
# TABLETS
# ==========================

{"category":"Tablet","name":"Apple iPad Air M3","price":699.99},
{"category":"Tablet","name":"Samsung Galaxy Tab S10+","price":999.99},
{"category":"Tablet","name":"OnePlus Pad 2","price":549.99},
{"category":"Tablet","name":"HONOR MagicPad 2","price":649.99},
{"category":"Tablet","name":"Lenovo Tab Plus","price":329.99},

# ==========================
# WATCHES
# ==========================

{"category":"Watch","name":"Garmin Instinct 3 Solar","price":499.99},
{"category":"Watch","name":"COROS Pace Pro","price":349.99},
{"category":"Watch","name":"Fitbit Sense 3","price":299.99},
{"category":"Watch","name":"Suunto Race S","price":399.99},
{"category":"Watch","name":"Casio Edifice ECB-2200","price":249.99},

# ==========================
# CAMERAS
# ==========================

{"category":"Camera","name":"Sony A6700 Mirrorless Camera","price":1499.99},
{"category":"Camera","name":"Canon PowerShot V10","price":429.99},
{"category":"Camera","name":"Insta360 X4 Action Camera","price":499.99},
{"category":"Camera","name":"DJI Action 5 Pro","price":399.99},
{"category":"Camera","name":"Fujifilm Instax Mini 99","price":199.99},

# ==========================
# GAMING
# ==========================

{"category":"Gaming","name":"SteelSeries Apex Pro Keyboard","price":199.99},
{"category":"Gaming","name":"HyperX Cloud III Wireless","price":169.99},
{"category":"Gaming","name":"Logitech G502 X Plus Mouse","price":159.99},
{"category":"Gaming","name":"Elgato Stream Deck XL","price":249.99},
{"category":"Gaming","name":"Nintendo Switch Pro Controller","price":69.99},

# ==========================
# ELECTRONICS
# ==========================

{"category":"Electronics","name":"Sony SRS-XG300 Speaker","price":299.99},
{"category":"Electronics","name":"Apple AirPods 4 ANC","price":179.99},
{"category":"Electronics","name":"Samsung Galaxy Buds3 Pro","price":249.99},
{"category":"Electronics","name":"DJI Mic 2 Wireless Microphone","price":349.99},
{"category":"Electronics","name":"EcoFlow River 2 Portable Power Station","price":249.99},

# ==========================
# COMPUTER
# ==========================

{"category":"Computer","name":"Kingston Fury Beast DDR5 32GB","price":149.99},
{"category":"Computer","name":"Samsung 990 EVO Plus 2TB SSD","price":189.99},
{"category":"Computer","name":"ASUS TUF RTX 5070 Graphics Card","price":699.99},
{"category":"Computer","name":"AMD Ryzen 7 9800X3D Processor","price":479.99},
{"category":"Computer","name":"MSI MAG B850 Tomahawk Motherboard","price":279.99},

# ==========================
# HOME & OFFICE
# ==========================

{"category":"Home & Office","name":"Ergonomic Mesh Office Chair","price":299.99},
{"category":"Home & Office","name":"L-Shaped Computer Desk","price":249.99},
{"category":"Home & Office","name":"Fireproof Document Safe","price":189.99},
{"category":"Home & Office","name":"Adjustable Monitor Stand","price":69.99},
{"category":"Home & Office","name":"Portable Whiteboard Easel","price":99.99},

# ==========================
# APPLIANCES
# ==========================

{"category":"Appliances","name":"Bosch Series 8 Dishwasher","price":1199.99},
{"category":"Appliances","name":"LG InstaView Refrigerator","price":2499.99},
{"category":"Appliances","name":"Samsung Bespoke AI Washer","price":1499.99},
{"category":"Appliances","name":"Ninja Creami Ice Cream Maker","price":229.99},
{"category":"Appliances","name":"KitchenAid Artisan Stand Mixer","price":449.99},


]

# =====================================================
# SEED COMMAND
# =====================================================

class Command(BaseCommand):
    help = "Seed warehouse products"

    def handle(self, *args, **kwargs):

        created = 0
        skipped = 0

        for item in PRODUCTS:

            # -----------------------------------------
            # Category
            # -----------------------------------------

            category, _ = WarehouseCategory.objects.get_or_create(
                name=item["category"],
                defaults={
                    "is_active": True,
                },
            )

            name = item["name"]

            # -----------------------------------------
            # Skip duplicate products
            # -----------------------------------------

            if WarehouseProduct.objects.filter(
                name=name,
                category=category,
            ).exists():

                skipped += 1
                continue

            # -----------------------------------------
            # Pricing
            # -----------------------------------------

            price = Decimal(str(item["price"]))

            old_price = (
                price * Decimal("1.20")
            ).quantize(
                Decimal("0.01")
            )

            estimated_profit = (
                price * Decimal("0.15")
            ).quantize(
                Decimal("0.01")
            )

            estimated_shipping_fee = Decimal(
                random.randint(5, 30)
            )

            estimated_processing_fee = Decimal(
                random.randint(1, 10)
            )

            adjective = random.choice(ADJECTIVES)

            features = FEATURES.get( category.name,
            [
                "excellent quality", "reliable performance"
            ]
            )
            selected = random.sample(
                features,
                min(3, len(features))
                )

            description = (
              f"The {name} is a {adjective} product designed for customers "
              f"who value quality, durability and performance. "
              f"It features {', '.join(selected)}, "
              f"making it an excellent choice for everyday use. "
              f"Manufactured with attention to detail and dependable materials, "
              f"this product offers outstanding value, reliable operation "
              f"and a modern user experience suitable for both personal "
              f"and professional use."
              )


            # -----------------------------------------
            # Create Product
            # -----------------------------------------

            WarehouseProduct.objects.create(

                category=category,

                name=name,

                description=description,

                price=price,

                old_price=old_price,

                estimated_profit=estimated_profit,

                estimated_shipping_fee=estimated_shipping_fee,

                estimated_processing_fee=estimated_processing_fee,

                rating=Decimal(
                    str(
                        round(
                            random.uniform(4.0, 5.0),
                            1,
                        )
                    )
                ),

                rating_count=random.randint(
                    100,
                    800,
                ),

                warehouse_stock=random.randint(
                    5000,
                    10000,
                ),

                import_count=random.randint(
                    100,
                    1000,
                ),

                order_count=random.randint(
                    100,
                    200,
                ),

                is_active=True,

                is_featured=random.choice(
                    [True, False]
                ),

                admin_note="Seed Batch",

            )

            created += 1

        # =====================================================
        # RESULT
        # =====================================================

        self.stdout.write("")

        self.stdout.write(
            self.style.SUCCESS(
                f"✓ Added: {created} products"
            )
        )

        self.stdout.write(
            self.style.WARNING(
                f"✓ Skipped: {skipped} duplicate products"
            )
        )

        self.stdout.write(
            self.style.SUCCESS(
                f"✓ Total Warehouse Products: {WarehouseProduct.objects.count()}"
            )
        )

        self.stdout.write("")



