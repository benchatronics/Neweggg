import random
from decimal import Decimal

from django.core.management.base import BaseCommand

from newegg_app.warehouse_store_model import (
    WarehouseCategory,
    WarehouseProduct,
)


# =====================================================
# ADD YOUR PRODUCTS HERE
# =====================================================

PRODUCTS = [

# ==========================
# BABY
# ==========================

{"category":"Baby","name":"Baby Travel Stroller","price":249.99},
{"category":"Baby","name":"Baby Car Seat","price":199.99},
{"category":"Baby","name":"Electric Baby Bottle Warmer","price":49.99},
{"category":"Baby","name":"Baby Diaper Backpack","price":69.99},
{"category":"Baby","name":"Baby Safety Playpen","price":159.99},

# ==========================
# TOYS
# ==========================

{"category":"Toys","name":"LEGO City Police Station","price":109.99},
{"category":"Toys","name":"Remote Control Monster Truck","price":89.99},
{"category":"Toys","name":"Educational Alphabet Blocks","price":29.99},
{"category":"Toys","name":"Kids Kitchen Play Set","price":79.99},
{"category":"Toys","name":"Electric Ride-On Car","price":329.99},

# ==========================
# TOOLS
# ==========================

{"category":"Tools","name":"DeWalt Cordless Drill Kit","price":189.99},
{"category":"Tools","name":"Stanley 150-Piece Tool Set","price":129.99},
{"category":"Tools","name":"Bosch Laser Distance Meter","price":99.99},
{"category":"Tools","name":"Heavy Duty Hydraulic Jack","price":149.99},
{"category":"Tools","name":"Adjustable Wrench Set","price":59.99},

# ==========================
# AUTOMOTIVE
# ==========================

{"category":"Automotive","name":"Portable Car Jump Starter","price":139.99},
{"category":"Automotive","name":"Digital Tire Inflator","price":49.99},
{"category":"Automotive","name":"Car Vacuum Cleaner","price":59.99},
{"category":"Automotive","name":"Wireless Car Phone Holder","price":29.99},
{"category":"Automotive","name":"Dash Camera 4K","price":179.99},

# ==========================
# SMART HOME
# ==========================

{"category":"Smart Home","name":"Google Nest Hub","price":129.99},
{"category":"Smart Home","name":"Amazon Echo Show 8","price":149.99},
{"category":"Smart Home","name":"Smart WiFi Light Bulb Pack","price":39.99},
{"category":"Smart Home","name":"Smart Door Lock","price":249.99},
{"category":"Smart Home","name":"Smart Video Doorbell","price":199.99},

# ==========================
# AUDIO
# ==========================

{"category":"Audio","name":"Bose QuietComfort Ultra Headphones","price":429.99},
{"category":"Audio","name":"Marshall Acton III Speaker","price":299.99},
{"category":"Audio","name":"Audio-Technica AT2020 Microphone","price":119.99},
{"category":"Audio","name":"Focusrite Scarlett Solo","price":149.99},
{"category":"Audio","name":"JBL PartyBox Club 120","price":549.99},

# ==========================
# KITCHEN
# ==========================

{"category":"Kitchen","name":"KitchenAid Food Processor","price":249.99},
{"category":"Kitchen","name":"Nespresso Vertuo Coffee Machine","price":229.99},
{"category":"Kitchen","name":"Chef Knife 8 Inch","price":89.99},
{"category":"Kitchen","name":"Non-Stick Cookware Set","price":179.99},
{"category":"Kitchen","name":"Digital Kitchen Scale","price":39.99},

# ==========================
# OUTDOOR
# ==========================

{"category":"Outdoor","name":"Camping Sleeping Bag","price":89.99},
{"category":"Outdoor","name":"Portable Camping Stove","price":79.99},
{"category":"Outdoor","name":"4-Person Camping Tent","price":249.99},
{"category":"Outdoor","name":"Rechargeable Camping Lantern","price":44.99},
{"category":"Outdoor","name":"Foldable Camping Chair","price":59.99},

# ==========================
# GARDEN
# ==========================

{"category":"Garden","name":"Electric Lawn Mower","price":399.99},
{"category":"Garden","name":"Garden Hose 50ft","price":49.99},
{"category":"Garden","name":"Pressure Washer","price":299.99},
{"category":"Garden","name":"Cordless Leaf Blower","price":179.99},
{"category":"Garden","name":"Garden Tool Kit","price":69.99},

# ==========================
# OFFICE
# ==========================

{"category":"Office","name":"HP Color LaserJet Printer","price":449.99},
{"category":"Office","name":"Paper Shredder","price":99.99},
{"category":"Office","name":"Conference Webcam 4K","price":199.99},
{"category":"Office","name":"Adjustable Laptop Stand","price":59.99},
{"category":"Office","name":"Wireless Presentation Clicker","price":39.99},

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

            # -----------------------------------------
            # Create Product
            # -----------------------------------------

            WarehouseProduct.objects.create(

                category=category,

                name=name,

                description=(
                    f"Premium {name} "
                    "with excellent quality, "
                    "durability and reliable performance."
                ),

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
                    20,
                    800,
                ),

                warehouse_stock=random.randint(
                    20,
                    300,
                ),

                import_count=random.randint(
                    0,
                    150,
                ),

                order_count=random.randint(
                    0,
                    80,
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