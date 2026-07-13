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
# CLEANING SUPPLIES
# ==========================

{"category":"Cleaning Supplies","name":"Robot Window Cleaner","price":329.99},
{"category":"Cleaning Supplies","name":"Cordless Stick Vacuum Cleaner","price":499.99},
{"category":"Cleaning Supplies","name":"Wet & Dry Vacuum Cleaner","price":279.99},
{"category":"Cleaning Supplies","name":"Portable Carpet Cleaner","price":249.99},
{"category":"Cleaning Supplies","name":"High Pressure Steam Cleaner","price":189.99},

{"category":"Cleaning Supplies","name":"Spin Mop Bucket Set","price":59.99},
{"category":"Cleaning Supplies","name":"Professional Microfiber Mop","price":39.99},
{"category":"Cleaning Supplies","name":"Flat Floor Mop","price":29.99},
{"category":"Cleaning Supplies","name":"Commercial Broom Set","price":24.99},
{"category":"Cleaning Supplies","name":"Heavy Duty Dust Pan","price":18.99},

{"category":"Cleaning Supplies","name":"Microfiber Cleaning Cloth 24 Pack","price":22.99},
{"category":"Cleaning Supplies","name":"Glass Cleaning Kit","price":19.99},
{"category":"Cleaning Supplies","name":"Window Squeegee","price":16.99},
{"category":"Cleaning Supplies","name":"Toilet Cleaning Brush Set","price":14.99},
{"category":"Cleaning Supplies","name":"Tile Scrubbing Brush","price":15.99},

{"category":"Cleaning Supplies","name":"Dust Removal Duster","price":17.99},
{"category":"Cleaning Supplies","name":"Extendable Ceiling Duster","price":24.99},
{"category":"Cleaning Supplies","name":"Lint Roller Pack","price":13.99},
{"category":"Cleaning Supplies","name":"Reusable Cleaning Sponge Set","price":12.99},
{"category":"Cleaning Supplies","name":"Magic Cleaning Eraser Pack","price":14.99},

{"category":"Cleaning Supplies","name":"Trash Bin 50L","price":44.99},
{"category":"Cleaning Supplies","name":"Touchless Motion Sensor Bin","price":119.99},
{"category":"Cleaning Supplies","name":"Kitchen Waste Bin","price":39.99},
{"category":"Cleaning Supplies","name":"Laundry Basket with Wheels","price":49.99},
{"category":"Cleaning Supplies","name":"Collapsible Laundry Hamper","price":29.99},

{"category":"Cleaning Supplies","name":"Garment Steamer","price":89.99},
{"category":"Cleaning Supplies","name":"Steam Iron Deluxe","price":79.99},
{"category":"Cleaning Supplies","name":"Ironing Board Premium","price":69.99},
{"category":"Cleaning Supplies","name":"Fabric Shaver","price":29.99},
{"category":"Cleaning Supplies","name":"Electric Lint Remover","price":24.99},

{"category":"Cleaning Supplies","name":"Air Freshener Dispenser","price":49.99},
{"category":"Cleaning Supplies","name":"Automatic Soap Dispenser","price":34.99},
{"category":"Cleaning Supplies","name":"Touchless Hand Sanitizer Stand","price":99.99},
{"category":"Cleaning Supplies","name":"Bathroom Cleaning Caddy","price":24.99},
{"category":"Cleaning Supplies","name":"Cleaning Storage Cabinet","price":169.99},

{"category":"Cleaning Supplies","name":"Commercial Floor Scrubber","price":1499.99},
{"category":"Cleaning Supplies","name":"Floor Polishing Machine","price":1199.99},
{"category":"Cleaning Supplies","name":"Industrial Vacuum Machine","price":1699.99},
{"category":"Cleaning Supplies","name":"Pressure Spray Bottle 2L","price":14.99},
{"category":"Cleaning Supplies","name":"Chemical Resistant Spray Bottle","price":18.99},

{"category":"Cleaning Supplies","name":"Cleaning Utility Cart","price":289.99},
{"category":"Cleaning Supplies","name":"Janitor Mop Bucket","price":119.99},
{"category":"Cleaning Supplies","name":"Commercial Dust Mop","price":49.99},
{"category":"Cleaning Supplies","name":"Floor Warning Sign","price":19.99},
{"category":"Cleaning Supplies","name":"Cleaning Gloves 12 Pair Pack","price":21.99},

{"category":"Cleaning Supplies","name":"Disinfectant Wipes 500 Count","price":24.99},
{"category":"Cleaning Supplies","name":"Odor Eliminator Spray","price":16.99},
{"category":"Cleaning Supplies","name":"Stainless Steel Cleaner","price":18.99},
{"category":"Cleaning Supplies","name":"Wood Furniture Polish","price":17.99},
{"category":"Cleaning Supplies","name":"Leather Care Cleaning Kit","price":39.99},


# ==========================
# PARTY SUPPLIES
# ==========================

{"category":"Party Supplies","name":"Premium Balloon Arch Kit","price":59.99},
{"category":"Party Supplies","name":"LED Balloon Set","price":24.99},
{"category":"Party Supplies","name":"Birthday Decoration Kit","price":49.99},
{"category":"Party Supplies","name":"Wedding Decoration Package","price":129.99},
{"category":"Party Supplies","name":"Artificial Flower Wall","price":249.99},
{"category":"Party Supplies","name":"Photo Booth Backdrop Stand","price":139.99},
{"category":"Party Supplies","name":"Portable Photo Booth","price":699.99},
{"category":"Party Supplies","name":"Confetti Cannon Set","price":39.99},
{"category":"Party Supplies","name":"LED Party Light","price":89.99},
{"category":"Party Supplies","name":"Smoke Machine","price":149.99},

# ==========================
# LIGHTING
# ==========================

{"category":"Lighting","name":"Crystal Chandelier","price":899.99},
{"category":"Lighting","name":"Modern Ceiling Light","price":179.99},
{"category":"Lighting","name":"LED Pendant Light","price":149.99},
{"category":"Lighting","name":"Outdoor Wall Lantern","price":79.99},
{"category":"Lighting","name":"Solar Garden Lamp","price":49.99},
{"category":"Lighting","name":"Smart LED Floor Lamp","price":129.99},
{"category":"Lighting","name":"Rechargeable Emergency Light","price":59.99},
{"category":"Lighting","name":"LED Flood Light 200W","price":99.99},
{"category":"Lighting","name":"Desk Reading Lamp","price":44.99},
{"category":"Lighting","name":"Touch Bedside Lamp","price":39.99},

# ==========================
# TRAVEL
# ==========================

{"category":"Travel","name":"20 Inch Carry-On Suitcase","price":149.99},
{"category":"Travel","name":"28 Inch Hard Shell Luggage","price":229.99},
{"category":"Travel","name":"Travel Neck Pillow","price":29.99},
{"category":"Travel","name":"Travel Organizer Cube Set","price":34.99},
{"category":"Travel","name":"Passport Holder Wallet","price":24.99},
{"category":"Travel","name":"RFID Travel Wallet","price":39.99},
{"category":"Travel","name":"Portable Luggage Scale","price":19.99},
{"category":"Travel","name":"Universal Travel Adapter","price":44.99},
{"category":"Travel","name":"Inflatable Foot Rest Pillow","price":29.99},
{"category":"Travel","name":"Travel Blanket Set","price":49.99},

# ==========================
# PET SUPPLIES
# ==========================

{"category":"Pet Supplies","name":"Automatic Pet Feeder","price":189.99},
{"category":"Pet Supplies","name":"Automatic Pet Water Fountain","price":69.99},
{"category":"Pet Supplies","name":"Cat Scratching Tree","price":139.99},
{"category":"Pet Supplies","name":"Cat Litter Box Enclosure","price":159.99},
{"category":"Pet Supplies","name":"Pet Grooming Vacuum Kit","price":249.99},
{"category":"Pet Supplies","name":"Bird Cage Deluxe","price":199.99},
{"category":"Pet Supplies","name":"Aquarium Starter Kit 100L","price":299.99},
{"category":"Pet Supplies","name":"Fish Tank Filter System","price":89.99},
{"category":"Pet Supplies","name":"Reptile Glass Terrarium","price":249.99},
{"category":"Pet Supplies","name":"Pet Carrier Backpack","price":79.99},

# ==========================
# BATHROOM
# ==========================

{"category":"Bathroom","name":"Rain Shower Head Set","price":169.99},
{"category":"Bathroom","name":"Bathroom Vanity Mirror","price":249.99},
{"category":"Bathroom","name":"Wall Mounted Towel Warmer","price":199.99},
{"category":"Bathroom","name":"Luxury Bathroom Cabinet","price":599.99},
{"category":"Bathroom","name":"Ceramic Wash Basin","price":179.99},
{"category":"Bathroom","name":"Automatic Toilet Flush Kit","price":149.99},
{"category":"Bathroom","name":"Bathroom Storage Shelf","price":59.99},
{"category":"Bathroom","name":"Bathroom Organizer Rack","price":39.99},
{"category":"Bathroom","name":"Luxury Shower Caddy","price":49.99},
{"category":"Bathroom","name":"Anti-Fog Bathroom Mirror","price":299.99},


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



