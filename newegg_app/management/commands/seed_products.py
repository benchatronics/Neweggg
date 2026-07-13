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
# PHONE
# ==========================

{"category":"Phone","name":"Google Pixel 10 XL","price":1099.99},
{"category":"Phone","name":"Honor GT Pro","price":699.99},
{"category":"Phone","name":"Realme GT Neo 7","price":579.99},
{"category":"Phone","name":"Vivo iQOO 13","price":799.99},
{"category":"Phone","name":"Nubia RedMagic Nova","price":899.99},

# ==========================
# LAPTOP
# ==========================

{"category":"Laptop","name":"Apple MacBook Pro M5 Max 16-inch","price":3899.99},
{"category":"Laptop","name":"ASUS ROG Zephyrus G16","price":2599.99},
{"category":"Laptop","name":"Lenovo ThinkBook 16 Gen 7","price":1399.99},
{"category":"Laptop","name":"Dell Alienware x16 R2","price":3199.99},
{"category":"Laptop","name":"MSI Creator Z17 HX Studio","price":2899.99},

# ==========================
# TABLET
# ==========================

{"category":"Tablet","name":"Samsung Galaxy Tab Active5 Pro","price":699.99},
{"category":"Tablet","name":"Lenovo Yoga Tab Plus","price":749.99},
{"category":"Tablet","name":"Xiaomi Pad 7","price":449.99},
{"category":"Tablet","name":"HONOR Pad V9","price":499.99},
{"category":"Tablet","name":"TCL NXTPAPER 14","price":549.99},

# ==========================
# CAMERA
# ==========================

{"category":"Camera","name":"Canon EOS R3","price":4999.99},
{"category":"Camera","name":"Sony FX3 Cinema Camera","price":3899.99},
{"category":"Camera","name":"Nikon Z9","price":5499.99},
{"category":"Camera","name":"Leica Q3","price":6299.99},
{"category":"Camera","name":"Panasonic Lumix GH7","price":2199.99},

# ==========================
# WATCH
# ==========================

{"category":"Watch","name":"Apple Watch Ultra 3","price":799.99},
{"category":"Watch","name":"Samsung Galaxy Watch 8 Classic","price":449.99},
{"category":"Watch","name":"Garmin Approach S70","price":649.99},
{"category":"Watch","name":"Casio Pro Trek PRW-6900","price":399.99},
{"category":"Watch","name":"Suunto Vertical Titanium","price":799.99},

# ==========================
# GAMING
# ==========================

{"category":"Gaming","name":"Sony INZONE H9 Gaming Headset","price":299.99},
{"category":"Gaming","name":"Corsair Darkstar Wireless Mouse","price":169.99},
{"category":"Gaming","name":"Razer Huntsman V3 Pro","price":249.99},
{"category":"Gaming","name":"ASUS ROG Swift OLED PG32UCDM","price":1299.99},
{"category":"Gaming","name":"Elgato Facecam Pro","price":299.99},

# ==========================
# COMPUTER
# ==========================

{"category":"Computer","name":"NVIDIA RTX 5080 Founders Edition","price":1299.99},
{"category":"Computer","name":"Corsair Dominator Titanium DDR5 96GB","price":599.99},
{"category":"Computer","name":"Gigabyte AORUS X870E Master","price":549.99},
{"category":"Computer","name":"Samsung 990 Pro 4TB SSD","price":379.99},
{"category":"Computer","name":"NZXT Kraken Elite 360 RGB","price":329.99},

# ==========================
# HOME & OFFICE
# ==========================

{"category":"Home & Office","name":"Executive Walnut Office Desk","price":899.99},
{"category":"Home & Office","name":"Luxury Mesh Ergonomic Chair","price":599.99},
{"category":"Home & Office","name":"Oak Book Display Shelf","price":279.99},
{"category":"Home & Office","name":"Smart Filing Storage Cabinet","price":349.99},
{"category":"Home & Office","name":"Reception Lounge Sofa","price":1199.99},

# ==========================
# APPLIANCES
# ==========================

{"category":"Appliances","name":"LG WashTower Laundry Center","price":2599.99},
{"category":"Appliances","name":"Samsung Family Hub Refrigerator","price":3499.99},
{"category":"Appliances","name":"Dyson Gen5 Detect Vacuum","price":949.99},
{"category":"Appliances","name":"Breville Barista Touch Impress","price":1499.99},
{"category":"Appliances","name":"Philips Dual Basket Air Fryer XXL","price":299.99},

# ==========================
# ELECTRONICS
# ==========================

{"category":"Electronics","name":"Sony Bravia 9 Mini LED TV 75 Inch","price":3999.99},
{"category":"Electronics","name":"LG OLED evo C5 65 Inch","price":2799.99},
{"category":"Electronics","name":"Anker SOLIX F2000 Power Station","price":1799.99},
{"category":"Electronics","name":"Marshall Stanmore III Speaker","price":379.99},
{"category":"Electronics","name":"Sonos Arc Ultra Soundbar","price":999.99},


# ==========================
# PHONE
# ==========================

{"category":"Phone","name":"Honor X70","price":399.99},
{"category":"Phone","name":"Tecno Spark 40 Pro","price":329.99},
{"category":"Phone","name":"Infinix Note 50 Pro","price":379.99},
{"category":"Phone","name":"Redmi Note 15 5G","price":299.99},
{"category":"Phone","name":"Vivo V50 Lite","price":449.99},

# ==========================
# LAPTOP
# ==========================

{"category":"Laptop","name":"MSI Prestige 16 AI Studio","price":2199.99},
{"category":"Laptop","name":"Huawei MateBook X Pro","price":1999.99},
{"category":"Laptop","name":"Acer Aspire Go 15","price":749.99},
{"category":"Laptop","name":"Dell XPS 14","price":2299.99},
{"category":"Laptop","name":"HP Envy x360 15","price":1399.99},

# ==========================
# TABLET
# ==========================

{"category":"Tablet","name":"Lenovo Xiaoxin Pad Pro","price":479.99},
{"category":"Tablet","name":"Doogee T40 Pro","price":289.99},
{"category":"Tablet","name":"Teclast P50 AI","price":249.99},
{"category":"Tablet","name":"Huawei MatePad SE 11","price":279.99},
{"category":"Tablet","name":"Alldocube iPlay 70","price":219.99},

# ==========================
# CAMERA
# ==========================

{"category":"Camera","name":"Sony Alpha A1 II","price":6499.99},
{"category":"Camera","name":"Canon EOS C80 Cinema Camera","price":5499.99},
{"category":"Camera","name":"Nikon Z8","price":3999.99},
{"category":"Camera","name":"Sigma BF Mirrorless Camera","price":1999.99},
{"category":"Camera","name":"Kodak PixPro AZ528","price":329.99},

# ==========================
# WATCH
# ==========================

{"category":"Watch","name":"Garmin Lily 2 Active","price":299.99},
{"category":"Watch","name":"Amazfit Active 2","price":179.99},
{"category":"Watch","name":"CMF Watch Pro 2","price":99.99},
{"category":"Watch","name":"OnePlus Watch 3","price":349.99},
{"category":"Watch","name":"Xiaomi Watch S4","price":199.99},

# ==========================
# GAMING
# ==========================

{"category":"Gaming","name":"Corsair Scimitar Elite Mouse","price":109.99},
{"category":"Gaming","name":"Razer BlackShark V2 Pro","price":199.99},
{"category":"Gaming","name":"ASUS ROG Falchion RX Keyboard","price":169.99},
{"category":"Gaming","name":"AverMedia Live Gamer Ultra","price":179.99},
{"category":"Gaming","name":"SteelSeries QcK Prism XL Mouse Pad","price":69.99},

# ==========================
# COMPUTER
# ==========================

{"category":"Computer","name":"AMD Ryzen 9 9950X3D","price":699.99},
{"category":"Computer","name":"Intel Core Ultra 9 285K","price":629.99},
{"category":"Computer","name":"G.Skill Trident Z5 RGB 64GB","price":289.99},
{"category":"Computer","name":"ASUS ProArt X870E Creator WiFi","price":499.99},
{"category":"Computer","name":"Samsung 9100 Pro 2TB SSD","price":269.99},

# ==========================
# HOME & OFFICE
# ==========================

{"category":"Home & Office","name":"Executive Leather Office Sofa","price":899.99},
{"category":"Home & Office","name":"Walnut Conference Table","price":1299.99},
{"category":"Home & Office","name":"Steel Mobile Pedestal Cabinet","price":159.99},
{"category":"Home & Office","name":"Premium Reception Desk","price":1499.99},
{"category":"Home & Office","name":"Smart Height Adjustable Desk","price":649.99},

# ==========================
# APPLIANCES
# ==========================

{"category":"Appliances","name":"Samsung Jet Bot Combo AI","price":1199.99},
{"category":"Appliances","name":"LG Styler Steam Closet","price":1899.99},
{"category":"Appliances","name":"Bosch Built-in Oven","price":999.99},
{"category":"Appliances","name":"Whirlpool Double Door Refrigerator","price":1599.99},
{"category":"Appliances","name":"Midea Smart Dishwasher","price":749.99},

# ==========================
# ELECTRONICS
# ==========================

{"category":"Electronics","name":"Apple HomePod 2","price":299.99},
{"category":"Electronics","name":"Bose Smart Soundbar 900","price":899.99},
{"category":"Electronics","name":"LG UltraFine 5K Monitor","price":1299.99},
{"category":"Electronics","name":"Yeelight Smart Ceiling Light","price":149.99},
{"category":"Electronics","name":"DJI Power 1000 Portable Station","price":999.99},


# ==========================
# PHONE
# ==========================

{"category":"Phone","name":"Xiaomi MIX Flip 2","price":1199.99},
{"category":"Phone","name":"Motorola Moto G96 5G","price":449.99},
{"category":"Phone","name":"Huawei Pura 80 Ultra","price":1499.99},
{"category":"Phone","name":"Honor X9c Smart","price":399.99},
{"category":"Phone","name":"Realme 15 Pro Plus","price":529.99},

# ==========================
# LAPTOP
# ==========================

{"category":"Laptop","name":"HP Elite Dragonfly G5","price":2399.99},
{"category":"Laptop","name":"Dell Pro Max 16 Plus","price":2199.99},
{"category":"Laptop","name":"Acer TravelMate P6","price":1699.99},
{"category":"Laptop","name":"ASUS Chromebook Plus CX34","price":649.99},
{"category":"Laptop","name":"Lenovo ThinkPad T16 Gen 4","price":1999.99},

# ==========================
# TABLET
# ==========================

{"category":"Tablet","name":"Blackview Active 10 Pro","price":499.99},
{"category":"Tablet","name":"Doogee U11 Tablet","price":229.99},
{"category":"Tablet","name":"Oukitel OT8","price":259.99},
{"category":"Tablet","name":"Lenovo Tab K11 Plus","price":329.99},
{"category":"Tablet","name":"Huawei MatePad Air","price":599.99},

# ==========================
# CAMERA
# ==========================

{"category":"Camera","name":"Sony Alpha A7R V","price":3899.99},
{"category":"Camera","name":"Canon EOS R5 Mark II","price":4299.99},
{"category":"Camera","name":"Fujifilm X100VI","price":1799.99},
{"category":"Camera","name":"DJI Air 3S Drone","price":1499.99},
{"category":"Camera","name":"Insta360 GO 3S","price":399.99},

# ==========================
# WATCH
# ==========================

{"category":"Watch","name":"Garmin Enduro 3","price":899.99},
{"category":"Watch","name":"Citizen Series 8 Automatic","price":1099.99},
{"category":"Watch","name":"Bulova Lunar Pilot","price":699.99},
{"category":"Watch","name":"Casio Oceanus OCW-T4000","price":1199.99},
{"category":"Watch","name":"Huawei Watch Ultimate","price":799.99},

# ==========================
# GAMING
# ==========================

{"category":"Gaming","name":"Logitech G915 X Lightspeed Keyboard","price":249.99},
{"category":"Gaming","name":"Razer DeathAdder V4 Pro","price":169.99},
{"category":"Gaming","name":"HyperX Alloy Rise Keyboard","price":199.99},
{"category":"Gaming","name":"AOC AGON PRO OLED Monitor","price":999.99},
{"category":"Gaming","name":"Corsair Virtuoso Max Wireless","price":329.99},

# ==========================
# COMPUTER
# ==========================

{"category":"Computer","name":"AMD Radeon RX 8900 XT","price":1099.99},
{"category":"Computer","name":"Intel Arc B770 Graphics Card","price":649.99},
{"category":"Computer","name":"Kingston Fury Renegade 4TB SSD","price":399.99},
{"category":"Computer","name":"Corsair 1000D Super Tower Case","price":599.99},
{"category":"Computer","name":"Noctua NF-A14 PWM Fan Kit","price":99.99},

# ==========================
# HOME & OFFICE
# ==========================

{"category":"Home & Office","name":"Premium Executive Meeting Table","price":1899.99},
{"category":"Home & Office","name":"Luxury Leather Visitor Chair","price":399.99},
{"category":"Home & Office","name":"Smart Office Storage Locker","price":499.99},
{"category":"Home & Office","name":"Wooden Display Cabinet","price":599.99},
{"category":"Home & Office","name":"Modern Home Study Table","price":299.99},

# ==========================
# APPLIANCES
# ==========================

{"category":"Appliances","name":"Samsung WindFree Air Conditioner","price":1399.99},
{"category":"Appliances","name":"LG InstaView Dishwasher","price":1099.99},
{"category":"Appliances","name":"Bosch Series 8 Dryer","price":1399.99},
{"category":"Appliances","name":"Panasonic Smart Refrigerator","price":1899.99},
{"category":"Appliances","name":"Sharp Microwave Grill Oven","price":349.99},

# ==========================
# ELECTRONICS
# ==========================

{"category":"Electronics","name":"Apple TV 4K 2026","price":179.99},
{"category":"Electronics","name":"Google Nest WiFi Pro 3-Pack","price":399.99},
{"category":"Electronics","name":"TP-Link Omada ER8411 Router","price":449.99},
{"category":"Electronics","name":"Ubiquiti UniFi U7 Pro Access Point","price":219.99},
{"category":"Electronics","name":"ViewSonic VX2758A-4K Monitor","price":449.99},


# ==========================
# PHONE
# ==========================

{"category":"Phone","name":"Meizu Lucky 09","price":349.99},
{"category":"Phone","name":"Realme C75 Ultra","price":279.99},
{"category":"Phone","name":"Tecno Pova 7 Ultra","price":419.99},
{"category":"Phone","name":"Infinix Zero Ultra 2","price":649.99},
{"category":"Phone","name":"ZTE Blade V70 Max","price":299.99},

# ==========================
# LAPTOP
# ==========================

{"category":"Laptop","name":"ASUS TUF Gaming A18","price":1899.99},
{"category":"Laptop","name":"Gigabyte G6X Gaming Laptop","price":1499.99},
{"category":"Laptop","name":"Dell Vostro 16","price":1199.99},
{"category":"Laptop","name":"HP ProBook 460 G11","price":1299.99},
{"category":"Laptop","name":"Lenovo IdeaPad Pro 5i","price":1399.99},

# ==========================
# TABLET
# ==========================

{"category":"Tablet","name":"OnePlus Pad Go 2","price":399.99},
{"category":"Tablet","name":"Acer Iconia X12","price":469.99},
{"category":"Tablet","name":"Chuwi Hi10 Max","price":289.99},
{"category":"Tablet","name":"Blackview Mega 2","price":249.99},
{"category":"Tablet","name":"Xiaomi Redmi Pad 3","price":299.99},

# ==========================
# WATCH
# ==========================

{"category":"Watch","name":"Garmin Vivoactive 6","price":349.99},
{"category":"Watch","name":"Polar Ignite 4","price":299.99},
{"category":"Watch","name":"Timex Expedition North Solar","price":249.99},
{"category":"Watch","name":"Citizen Eco-Drive Sport","price":379.99},
{"category":"Watch","name":"Casio Vintage A168 Premium","price":99.99},

# ==========================
# CAMERA
# ==========================

{"category":"Camera","name":"Canon PowerShot SX70 HS","price":699.99},
{"category":"Camera","name":"Sony Alpha A6400","price":999.99},
{"category":"Camera","name":"Nikon D780 DSLR","price":1999.99},
{"category":"Camera","name":"OM System Tough TG-7","price":549.99},
{"category":"Camera","name":"Fujifilm X-S20","price":1399.99},

# ==========================
# GAMING
# ==========================

{"category":"Gaming","name":"Logitech G733 Lightspeed Headset","price":159.99},
{"category":"Gaming","name":"Razer Basilisk V4","price":129.99},
{"category":"Gaming","name":"Corsair MM700 RGB Mouse Pad","price":79.99},
{"category":"Gaming","name":"ASUS ROG Delta II Headset","price":249.99},
{"category":"Gaming","name":"HyperX QuadCast 2 Microphone","price":199.99},

# ==========================
# COMPUTER
# ==========================

{"category":"Computer","name":"ASUS Dual RTX 5070 OC","price":899.99},
{"category":"Computer","name":"Gigabyte RTX 5060 Ti Eagle","price":649.99},
{"category":"Computer","name":"MSI MPG X870 Carbon WiFi","price":459.99},
{"category":"Computer","name":"Seagate FireCuda 540 4TB SSD","price":449.99},
{"category":"Computer","name":"Corsair iCUE Link RX120 Fan Kit","price":159.99},

# ==========================
# APPLIANCES
# ==========================

{"category":"Appliances","name":"Hisense Smart Chest Freezer","price":799.99},
{"category":"Appliances","name":"Whirlpool Front Load Washer","price":999.99},
{"category":"Appliances","name":"Electrolux Steam Iron","price":149.99},
{"category":"Appliances","name":"Kenwood MultiPro Express","price":249.99},
{"category":"Appliances","name":"Russell Hobbs Toaster","price":69.99},

# ==========================
# HOME & OFFICE
# ==========================

{"category":"Home & Office","name":"Luxury Reception Counter","price":1699.99},
{"category":"Home & Office","name":"4 Door Steel Office Cabinet","price":459.99},
{"category":"Home & Office","name":"Designer Coffee Table","price":389.99},
{"category":"Home & Office","name":"Executive Visitor Sofa","price":999.99},
{"category":"Home & Office","name":"Adjustable Office Footrest","price":89.99},

# ==========================
# ELECTRONICS
# ==========================

{"category":"Electronics","name":"Samsung SmartThings Hub","price":149.99},
{"category":"Electronics","name":"Anker Prime 250W Charging Station","price":179.99},
{"category":"Electronics","name":"Belkin Thunderbolt 4 Dock Pro","price":329.99},
{"category":"Electronics","name":"Netgear Orbi 970 Mesh WiFi","price":1999.99},
{"category":"Electronics","name":"Epson EcoTank ET-2860 Printer","price":329.99},

# ==========================
# PHONE
# ==========================

{"category":"Phone","name":"Sharp Aquos R10","price":899.99},
{"category":"Phone","name":"Honor Play 70 Plus","price":319.99},
{"category":"Phone","name":"Realme Narzo 80x","price":259.99},
{"category":"Phone","name":"Tecno Spark Go 2","price":189.99},
{"category":"Phone","name":"Infinix Smart 10 HD","price":159.99},

# ==========================
# LAPTOP
# ==========================

{"category":"Laptop","name":"Samsung Galaxy Book Edge","price":1799.99},
{"category":"Laptop","name":"Acer Nitro 17","price":1599.99},
{"category":"Laptop","name":"MSI Cyborg 15 AI","price":1349.99},
{"category":"Laptop","name":"Lenovo Slim 7i Aura Edition","price":1899.99},
{"category":"Laptop","name":"Dell Latitude 5550","price":1699.99},

# ==========================
# TABLET
# ==========================

{"category":"Tablet","name":"Acer Iconia Tab P11","price":399.99},
{"category":"Tablet","name":"Honor Pad X10","price":329.99},
{"category":"Tablet","name":"Xiaomi Pad 7 Ultra","price":799.99},
{"category":"Tablet","name":"Doogee T50 Max","price":359.99},
{"category":"Tablet","name":"Blackview Tab 20 Pro","price":299.99},

# ==========================
# WATCH
# ==========================

{"category":"Watch","name":"Casio Edifice ECB-S100","price":299.99},
{"category":"Watch","name":"Timex Marlin Automatic","price":349.99},
{"category":"Watch","name":"Garmin Descent G2","price":749.99},
{"category":"Watch","name":"Huawei Watch Fit SE","price":169.99},
{"category":"Watch","name":"Fossil Neutra Chronograph","price":229.99},

# ==========================
# CAMERA
# ==========================

{"category":"Camera","name":"Canon EOS M200","price":649.99},
{"category":"Camera","name":"Sony RX100 VII","price":1399.99},
{"category":"Camera","name":"Nikon D850 DSLR","price":2799.99},
{"category":"Camera","name":"Fujifilm GFX100S II","price":4999.99},
{"category":"Camera","name":"Panasonic Lumix TZ99","price":649.99},

# ==========================
# GAMING
# ==========================

{"category":"Gaming","name":"Alienware AW3225QF OLED Monitor","price":1199.99},
{"category":"Gaming","name":"Corsair K70 Core RGB Keyboard","price":129.99},
{"category":"Gaming","name":"Razer Kraken V4 X","price":149.99},
{"category":"Gaming","name":"Logitech G309 Lightspeed Mouse","price":89.99},
{"category":"Gaming","name":"HyperX Pulsefire Saga Mouse","price":99.99},

# ==========================
# COMPUTER
# ==========================

{"category":"Computer","name":"Intel NUC 15 Pro Mini PC","price":899.99},
{"category":"Computer","name":"ASUS Prime X870-P WiFi","price":269.99},
{"category":"Computer","name":"Crucial Pro DDR5 96GB Kit","price":429.99},
{"category":"Computer","name":"Western Digital SN7100 SSD","price":229.99},
{"category":"Computer","name":"Lian Li O11 Vision Case","price":199.99},

# ==========================
# APPLIANCES
# ==========================

{"category":"Appliances","name":"Braun MultiQuick 9 Blender","price":179.99},
{"category":"Appliances","name":"De'Longhi Magnifica Evo Coffee Machine","price":799.99},
{"category":"Appliances","name":"Karcher K5 Pressure Washer","price":429.99},
{"category":"Appliances","name":"Philips Steam Generator Iron","price":349.99},
{"category":"Appliances","name":"Tefal Easy Fry Grill XXL","price":229.99},

# ==========================
# HOME & OFFICE
# ==========================

{"category":"Home & Office","name":"Industrial Metal Bookshelf","price":329.99},
{"category":"Home & Office","name":"Premium Executive Drawer Desk","price":899.99},
{"category":"Home & Office","name":"Luxury Waiting Room Sofa","price":1299.99},
{"category":"Home & Office","name":"Ergonomic Kneeling Chair","price":249.99},
{"category":"Home & Office","name":"Rolling Whiteboard Stand","price":179.99},

# ==========================
# ELECTRONICS
# ==========================

{"category":"Electronics","name":"Brother HL-L2460DW Laser Printer","price":249.99},
{"category":"Electronics","name":"Epson WorkForce Pro WF-4830","price":299.99},
{"category":"Electronics","name":"Philips Hue Starter Kit","price":229.99},
{"category":"Electronics","name":"Segway Ninebot Max G2 Scooter","price":999.99},
{"category":"Electronics","name":"XGIMI Horizon Ultra Projector","price":1699.99},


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



