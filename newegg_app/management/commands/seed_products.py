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
# BABY
# ==========================

{"category":"Baby","name":"Baby Monitor with Camera","price":129.99},
{"category":"Baby","name":"Convertible Baby High Chair","price":159.99},
{"category":"Baby","name":"Portable Baby Crib","price":189.99},
{"category":"Baby","name":"Baby Walker","price":79.99},
{"category":"Baby","name":"Silicone Baby Feeding Set","price":29.99},

# ==========================
# TOYS
# ==========================

{"category":"Toys","name":"Wooden Train Set","price":49.99},
{"category":"Toys","name":"Barbie Dreamhouse","price":249.99},
{"category":"Toys","name":"Hot Wheels Ultimate Garage","price":139.99},
{"category":"Toys","name":"Rubik's Cube Speed Edition","price":19.99},
{"category":"Toys","name":"Magnetic Building Blocks Set","price":59.99},

# ==========================
# TOOLS
# ==========================

{"category":"Tools","name":"Makita Impact Driver Kit","price":249.99},
{"category":"Tools","name":"Digital Multimeter","price":49.99},
{"category":"Tools","name":"Heavy Duty Tool Chest","price":399.99},
{"category":"Tools","name":"Cordless Heat Gun","price":89.99},
{"category":"Tools","name":"Electric Angle Grinder","price":129.99},

# ==========================
# GARDEN
# ==========================

{"category":"Garden","name":"Automatic Garden Sprinkler","price":39.99},
{"category":"Garden","name":"Outdoor Patio Umbrella","price":159.99},
{"category":"Garden","name":"Raised Garden Bed","price":119.99},
{"category":"Garden","name":"Solar Garden Lights Pack","price":49.99},
{"category":"Garden","name":"Garden Wheelbarrow","price":149.99},

# ==========================
# OUTDOOR
# ==========================

{"category":"Outdoor","name":"Inflatable Kayak","price":499.99},
{"category":"Outdoor","name":"Portable Picnic Table","price":119.99},
{"category":"Outdoor","name":"Camping Cookware Set","price":79.99},
{"category":"Outdoor","name":"Hiking Backpack 60L","price":149.99},
{"category":"Outdoor","name":"Binoculars 20x50","price":129.99},

# ==========================
# FOOD
# ==========================

{"category":"Food","name":"Organic Green Tea 100 Bags","price":18.99},
{"category":"Food","name":"Pure Maple Syrup 1L","price":29.99},
{"category":"Food","name":"Roasted Cashew Nuts 1kg","price":24.99},
{"category":"Food","name":"Natural Peanut Butter 1kg","price":16.99},
{"category":"Food","name":"Organic Chia Seeds 1kg","price":19.99},

# ==========================
# DOGS
# ==========================

{"category":"Dogs","name":"Automatic Pet Water Fountain","price":59.99},
{"category":"Dogs","name":"Foldable Dog Crate","price":129.99},
{"category":"Dogs","name":"Dog Grooming Kit","price":69.99},
{"category":"Dogs","name":"GPS Dog Tracker Collar","price":149.99},
{"category":"Dogs","name":"Luxury Leather Dog Leash","price":34.99},

# ==========================
# HOME & OFFICE
# ==========================

{"category":"Home & Office","name":"Digital Wall Clock","price":39.99},
{"category":"Home & Office","name":"Wooden Shoe Rack","price":119.99},
{"category":"Home & Office","name":"Modern Coffee Table","price":249.99},
{"category":"Home & Office","name":"3 Drawer Filing Cabinet","price":169.99},
{"category":"Home & Office","name":"Adjustable Floor Lamp","price":89.99},

# ==========================
# SPORTING GOODS
# ==========================

{"category":"Sporting Goods","name":"Olympic Barbell 20kg","price":249.99},
{"category":"Sporting Goods","name":"Punching Bag Set","price":199.99},
{"category":"Sporting Goods","name":"Exercise Bike","price":599.99},
{"category":"Sporting Goods","name":"Treadmill Pro","price":1299.99},
{"category":"Sporting Goods","name":"Kettlebell Set","price":149.99},

# ==========================
# KITCHEN
# ==========================

{"category":"Kitchen","name":"Bamboo Cutting Board Set","price":49.99},
{"category":"Kitchen","name":"Electric Pepper Grinder","price":34.99},
{"category":"Kitchen","name":"Vacuum Food Sealer Machine","price":119.99},
{"category":"Kitchen","name":"Stainless Steel Cookware Set","price":229.99},
{"category":"Kitchen","name":"Electric Egg Cooker","price":39.99},

# ==========================
# PHONE
# ==========================

{"category":"Phone","name":"realme GT 7 Pro","price":849.99},
{"category":"Phone","name":"Sony Xperia 1 VII","price":1299.99},
{"category":"Phone","name":"ASUS ROG Phone 9 Pro","price":1199.99},
{"category":"Phone","name":"nubia Z70 Ultra","price":899.99},
{"category":"Phone","name":"Tecno Phantom V Fold 2","price":999.99},

# ==========================
# LAPTOP
# ==========================

{"category":"Laptop","name":"Gigabyte Aorus 17X","price":2399.99},
{"category":"Laptop","name":"Razer Blade 16","price":2999.99},
{"category":"Laptop","name":"Alienware m18 R2","price":2899.99},
{"category":"Laptop","name":"Framework Laptop 16","price":1899.99},
{"category":"Laptop","name":"LG Gram Pro 16","price":1799.99},

# ==========================
# TABLET
# ==========================

{"category":"Tablet","name":"Xiaomi Pad 7 Pro","price":649.99},
{"category":"Tablet","name":"Google Pixel Tablet","price":499.99},
{"category":"Tablet","name":"Huawei MatePad Pro 13.2","price":899.99},
{"category":"Tablet","name":"Redmi Pad SE","price":249.99},
{"category":"Tablet","name":"Doogee T30 Max","price":349.99},

# ==========================
# WATCH
# ==========================

{"category":"Watch","name":"Garmin Venu 3","price":449.99},
{"category":"Watch","name":"Polar Vantage V3","price":599.99},
{"category":"Watch","name":"Tissot PRX Powermatic 80","price":725.00},
{"category":"Watch","name":"Seiko Prospex Diver","price":895.00},
{"category":"Watch","name":"Citizen Promaster Dive","price":495.00},

# ==========================
# CAMERA
# ==========================

{"category":"Camera","name":"Canon EOS R6 Mark II","price":2499.99},
{"category":"Camera","name":"Sony Alpha A7C II","price":2199.99},
{"category":"Camera","name":"Nikon Zf Mirrorless","price":1999.99},
{"category":"Camera","name":"Panasonic Lumix S5 II","price":1999.99},
{"category":"Camera","name":"Ricoh GR IIIx","price":1099.99},

# ==========================
# GAMING
# ==========================

{"category":"Gaming","name":"ASUS ROG Chakram X Mouse","price":149.99},
{"category":"Gaming","name":"Corsair K100 RGB Keyboard","price":229.99},
{"category":"Gaming","name":"Secretlab Titan Evo Chair","price":599.99},
{"category":"Gaming","name":"Elgato HD60 X Capture Card","price":199.99},
{"category":"Gaming","name":"AOC 27 Inch Gaming Monitor","price":329.99},

# ==========================
# COMPUTER
# ==========================

{"category":"Computer","name":"Intel Core Ultra 7 265K","price":459.99},
{"category":"Computer","name":"Corsair RM1000x Power Supply","price":199.99},
{"category":"Computer","name":"Noctua NH-D15 CPU Cooler","price":119.99},
{"category":"Computer","name":"WD Black SN850X 4TB SSD","price":329.99},
{"category":"Computer","name":"NZXT H9 Flow Case","price":199.99},

# ==========================
# APPLIANCES
# ==========================

{"category":"Appliances","name":"Dyson Purifier Cool TP10","price":499.99},
{"category":"Appliances","name":"Samsung Microwave Oven","price":249.99},
{"category":"Appliances","name":"Bosch Coffee Machine","price":899.99},
{"category":"Appliances","name":"Tefal Steam Iron","price":119.99},
{"category":"Appliances","name":"Midea Chest Freezer","price":699.99},

# ==========================
# HOME & OFFICE
# ==========================

{"category":"Home & Office","name":"Standing Bookshelf","price":219.99},
{"category":"Home & Office","name":"Executive Office Desk","price":499.99},
{"category":"Home & Office","name":"Wooden TV Console","price":329.99},
{"category":"Home & Office","name":"Modern Bedside Cabinet","price":149.99},
{"category":"Home & Office","name":"Memory Foam Office Cushion","price":49.99},

# ==========================
# ELECTRONICS
# ==========================

{"category":"Electronics","name":"TP-Link Archer BE800 Router","price":599.99},
{"category":"Electronics","name":"Synology DS224+ NAS","price":349.99},
{"category":"Electronics","name":"Google Chromecast 4K","price":69.99},
{"category":"Electronics","name":"Amazon Fire TV Stick 4K Max","price":59.99},
{"category":"Electronics","name":"Epson EcoTank ET-4850 Printer","price":449.99},


# ==========================
# PHONE
# ==========================

{"category":"Phone","name":"Honor 400 Pro","price":799.99},
{"category":"Phone","name":"Infinix Zero Flip","price":649.99},
{"category":"Phone","name":"RedMagic 10 Pro","price":999.99},
{"category":"Phone","name":"Meizu 22 Pro","price":899.99},
{"category":"Phone","name":"ZTE Axon 70 Ultra","price":849.99},

# ==========================
# LAPTOP
# ==========================

{"category":"Laptop","name":"Lenovo Legion Slim 7i","price":1899.99},
{"category":"Laptop","name":"ASUS ProArt P16","price":2199.99},
{"category":"Laptop","name":"Dell Precision 3591","price":2399.99},
{"category":"Laptop","name":"Acer Predator Helios Neo 16","price":1699.99},
{"category":"Laptop","name":"HP Pavilion Aero 13","price":1099.99},

# ==========================
# TABLET
# ==========================

{"category":"Tablet","name":"Blackview Mega 8","price":279.99},
{"category":"Tablet","name":"Teclast T65 Max","price":329.99},
{"category":"Tablet","name":"Microsoft Surface Pro 11","price":1399.99},
{"category":"Tablet","name":"Amazon Fire Max 11","price":229.99},
{"category":"Tablet","name":"Lenovo Legion Y700 Tablet","price":549.99},

# ==========================
# WATCH
# ==========================

{"category":"Watch","name":"Withings ScanWatch 2","price":349.99},
{"category":"Watch","name":"Mobvoi TicWatch Pro 5","price":329.99},
{"category":"Watch","name":"Garmin Epix Pro Gen 2","price":899.99},
{"category":"Watch","name":"Huawei Watch Fit 4 Pro","price":279.99},
{"category":"Watch","name":"Fossil Gen 7 Smartwatch","price":299.99},

# ==========================
# CAMERA
# ==========================

{"category":"Camera","name":"Canon EOS RP","price":1299.99},
{"category":"Camera","name":"Sony FX30 Cinema Camera","price":1799.99},
{"category":"Camera","name":"Nikon Coolpix P1100","price":1099.99},
{"category":"Camera","name":"OM System OM-1 Mark II","price":2199.99},
{"category":"Camera","name":"Leica D-Lux 8","price":1599.99},

# ==========================
# GAMING
# ==========================

{"category":"Gaming","name":"Razer Wolverine V3 Pro Controller","price":199.99},
{"category":"Gaming","name":"Thrustmaster T300 RS GT","price":449.99},
{"category":"Gaming","name":"SteelSeries Arctis Nova Pro","price":349.99},
{"category":"Gaming","name":"Logitech G Pro X Superlight 2","price":159.99},
{"category":"Gaming","name":"MSI MAG 274QRF Gaming Monitor","price":399.99},

# ==========================
# COMPUTER
# ==========================

{"category":"Computer","name":"Corsair Vengeance DDR5 64GB","price":269.99},
{"category":"Computer","name":"Gigabyte X870 AORUS Elite","price":329.99},
{"category":"Computer","name":"Intel Arc B580 Graphics Card","price":449.99},
{"category":"Computer","name":"Crucial T705 Gen5 SSD 2TB","price":289.99},
{"category":"Computer","name":"Cooler Master MasterLiquid 360","price":169.99},

# ==========================
# APPLIANCES
# ==========================

{"category":"Appliances","name":"Hisense Chest Freezer","price":749.99},
{"category":"Appliances","name":"Panasonic Bread Maker","price":199.99},
{"category":"Appliances","name":"Kenwood Chef XL Mixer","price":599.99},
{"category":"Appliances","name":"Electrolux Vacuum Cleaner","price":349.99},
{"category":"Appliances","name":"Haier Twin Tub Washing Machine","price":599.99},

# ==========================
# HOME & OFFICE
# ==========================

{"category":"Home & Office","name":"Adjustable Drafting Table","price":349.99},
{"category":"Home & Office","name":"Minimalist Office Bookshelf","price":199.99},
{"category":"Home & Office","name":"Rolling Storage Cabinet","price":169.99},
{"category":"Home & Office","name":"Luxury Executive Sofa Chair","price":699.99},
{"category":"Home & Office","name":"Glass Office Coffee Table","price":249.99},

# ==========================
# ELECTRONICS
# ==========================

{"category":"Electronics","name":"Netgear Nighthawk RS700 Router","price":699.99},
{"category":"Electronics","name":"Ubiquiti UniFi Dream Machine Pro","price":499.99},
{"category":"Electronics","name":"APC Smart UPS 1500VA","price":649.99},
{"category":"Electronics","name":"BenQ TK700 4K Projector","price":1599.99},
{"category":"Electronics","name":"ViewSonic VA2715 Monitor","price":189.99},



# ==========================
# PHONE
# ==========================

{"category":"Phone","name":"Honor Magic V3 Fold","price":1599.99},
{"category":"Phone","name":"Motorola Razr 60 Ultra","price":1199.99},
{"category":"Phone","name":"Tecno Camon 40 Premier","price":699.99},
{"category":"Phone","name":"Infinix GT 30 Pro","price":549.99},
{"category":"Phone","name":"Realme Narzo 80 Pro","price":429.99},

# ==========================
# LAPTOP
# ==========================

{"category":"Laptop","name":"ASUS ExpertBook B9","price":1999.99},
{"category":"Laptop","name":"Dell Latitude 7450","price":1849.99},
{"category":"Laptop","name":"HP ZBook Firefly 16","price":2299.99},
{"category":"Laptop","name":"Samsung Galaxy Book5 Pro","price":1699.99},
{"category":"Laptop","name":"Lenovo LOQ 15 Gaming Laptop","price":1299.99},

# ==========================
# TABLET
# ==========================

{"category":"Tablet","name":"Xiaomi Redmi Pad Pro 5G","price":379.99},
{"category":"Tablet","name":"Huawei MatePad 12X","price":649.99},
{"category":"Tablet","name":"Honor Pad X9 Pro","price":299.99},
{"category":"Tablet","name":"Blackview Tab 18","price":319.99},
{"category":"Tablet","name":"Lenovo Tab M11","price":229.99},

# ==========================
# WATCH
# ==========================

{"category":"Watch","name":"Garmin Fenix 8 Solar","price":1099.99},
{"category":"Watch","name":"Casio G-Shock Rangeman","price":499.99},
{"category":"Watch","name":"Citizen Tsuyosa Automatic","price":429.99},
{"category":"Watch","name":"Seiko 5 Sports GMT","price":459.99},
{"category":"Watch","name":"Huawei Watch D2","price":399.99},

# ==========================
# CAMERA
# ==========================

{"category":"Camera","name":"Canon EOS R100","price":699.99},
{"category":"Camera","name":"Sony ZV-1 II","price":899.99},
{"category":"Camera","name":"Panasonic Lumix G100D","price":749.99},
{"category":"Camera","name":"DJI Mini 4 Pro Drone","price":999.99},
{"category":"Camera","name":"Insta360 Ace Pro","price":449.99},

# ==========================
# GAMING
# ==========================

{"category":"Gaming","name":"ASUS TUF Gaming K3 Keyboard","price":89.99},
{"category":"Gaming","name":"HyperX Pulsefire Haste 2","price":79.99},
{"category":"Gaming","name":"Corsair HS80 RGB Wireless","price":149.99},
{"category":"Gaming","name":"PlayStation VR2","price":549.99},
{"category":"Gaming","name":"Xbox Elite Wireless Controller Series 2","price":179.99},

# ==========================
# COMPUTER
# ==========================

{"category":"Computer","name":"ASRock X870 Steel Legend Motherboard","price":299.99},
{"category":"Computer","name":"Samsung 9100 Pro SSD 4TB","price":429.99},
{"category":"Computer","name":"Kingston KC3000 2TB SSD","price":199.99},
{"category":"Computer","name":"be quiet! Dark Rock Pro 5","price":109.99},
{"category":"Computer","name":"Corsair iCUE 5000D Airflow Case","price":189.99},

# ==========================
# APPLIANCES
# ==========================

{"category":"Appliances","name":"LG CordZero Vacuum","price":699.99},
{"category":"Appliances","name":"Bosch Series 6 Washing Machine","price":949.99},
{"category":"Appliances","name":"Panasonic Steam Oven","price":549.99},
{"category":"Appliances","name":"Philips LatteGo Coffee Machine","price":799.99},
{"category":"Appliances","name":"TCL Smart Air Conditioner","price":899.99},

# ==========================
# HOME & OFFICE
# ==========================

{"category":"Home & Office","name":"Oak Executive Bookshelf","price":349.99},
{"category":"Home & Office","name":"Electric Recliner Chair","price":799.99},
{"category":"Home & Office","name":"Metal Filing Locker","price":219.99},
{"category":"Home & Office","name":"Adjustable Study Desk","price":279.99},
{"category":"Home & Office","name":"Modern TV Entertainment Unit","price":399.99},

# ==========================
# ELECTRONICS
# ==========================

{"category":"Electronics","name":"LG CineBeam Q Projector","price":1299.99},
{"category":"Electronics","name":"Anker SOLIX C800 Power Station","price":649.99},
{"category":"Electronics","name":"TP-Link Deco BE85 Mesh WiFi 7","price":999.99},
{"category":"Electronics","name":"Synology BeeStation","price":249.99},
{"category":"Electronics","name":"Dell UltraSharp 32 4K USB-C Hub Monitor","price":899.99},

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



