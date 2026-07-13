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
# HEALTH & MEDICAL
# ==========================

{"category":"Health & Medical","name":"Digital Blood Pressure Monitor","price":69.99},
{"category":"Health & Medical","name":"Finger Pulse Oximeter","price":29.99},
{"category":"Health & Medical","name":"Infrared Forehead Thermometer","price":39.99},
{"category":"Health & Medical","name":"Portable Nebulizer Machine","price":79.99},
{"category":"Health & Medical","name":"Blood Glucose Monitoring Kit","price":49.99},
{"category":"Health & Medical","name":"Digital Body Weight Scale","price":44.99},
{"category":"Health & Medical","name":"Electric Heating Pad","price":34.99},
{"category":"Health & Medical","name":"Hot Water Therapy Bottle","price":19.99},
{"category":"Health & Medical","name":"First Aid Emergency Kit","price":54.99},
{"category":"Health & Medical","name":"Adjustable Wheelchair","price":329.99},

{"category":"Health & Medical","name":"Foldable Walking Cane","price":39.99},
{"category":"Health & Medical","name":"Aluminum Walking Frame","price":89.99},
{"category":"Health & Medical","name":"Electric Toothbrush","price":79.99},
{"category":"Health & Medical","name":"Water Flosser","price":64.99},
{"category":"Health & Medical","name":"Orthopedic Neck Pillow","price":49.99},
{"category":"Health & Medical","name":"Memory Foam Back Support","price":34.99},
{"category":"Health & Medical","name":"Adjustable Knee Brace","price":24.99},
{"category":"Health & Medical","name":"Compression Ankle Support","price":19.99},
{"category":"Health & Medical","name":"Posture Corrector Belt","price":29.99},
{"category":"Health & Medical","name":"Portable Massage Gun","price":139.99},

{"category":"Health & Medical","name":"Shiatsu Neck Massager","price":89.99},
{"category":"Health & Medical","name":"Electric Foot Massager","price":169.99},
{"category":"Health & Medical","name":"Eye Massage Device","price":119.99},
{"category":"Health & Medical","name":"Rechargeable Heating Blanket","price":79.99},
{"category":"Health & Medical","name":"Digital Medicine Organizer","price":29.99},
{"category":"Health & Medical","name":"Adult Crutches","price":69.99},
{"category":"Health & Medical","name":"Portable Oxygen Concentrator","price":899.99},
{"category":"Health & Medical","name":"Steam Inhaler","price":34.99},
{"category":"Health & Medical","name":"Air Compression Leg Massager","price":189.99},
{"category":"Health & Medical","name":"Orthopedic Seat Cushion","price":44.99},

{"category":"Health & Medical","name":"Disposable Medical Gloves Box","price":14.99},
{"category":"Health & Medical","name":"Reusable Face Shield","price":12.99},
{"category":"Health & Medical","name":"Medical Stethoscope","price":69.99},
{"category":"Health & Medical","name":"Professional Otoscope","price":99.99},
{"category":"Health & Medical","name":"Digital ECG Monitor","price":299.99},
{"category":"Health & Medical","name":"Electronic Pill Crusher","price":39.99},
{"category":"Health & Medical","name":"Hospital Bedside Table","price":199.99},
{"category":"Health & Medical","name":"Foldable Shower Chair","price":89.99},
{"category":"Health & Medical","name":"Bathroom Safety Grab Bar","price":24.99},
{"category":"Health & Medical","name":"Anti-Slip Bath Mat","price":29.99},

{"category":"Health & Medical","name":"Adjustable Cervical Collar","price":19.99},
{"category":"Health & Medical","name":"Medical Ice Pack Set","price":24.99},
{"category":"Health & Medical","name":"Cold Therapy Wrap","price":34.99},
{"category":"Health & Medical","name":"Reusable Gel Heat Pack","price":22.99},
{"category":"Health & Medical","name":"Orthopedic Lumbar Support Belt","price":39.99},
{"category":"Health & Medical","name":"CPR Pocket Mask","price":16.99},
{"category":"Health & Medical","name":"Emergency Survival Blanket","price":12.99},
{"category":"Health & Medical","name":"Medical Storage Cabinet","price":249.99},
{"category":"Health & Medical","name":"Adjustable Examination Stool","price":149.99},
{"category":"Health & Medical","name":"Clinical Instrument Tray","price":59.99},


# ==========================
# MUSICAL INSTRUMENTS
# ==========================

{"category":"Musical Instruments","name":"Yamaha PSR-E383 Portable Keyboard","price":299.99},
{"category":"Musical Instruments","name":"Casio CT-S300 Electronic Keyboard","price":249.99},
{"category":"Musical Instruments","name":"Roland FP-30X Digital Piano","price":799.99},
{"category":"Musical Instruments","name":"Yamaha P-225 Digital Piano","price":899.99},
{"category":"Musical Instruments","name":"Alesis Recital Pro Digital Piano","price":449.99},

{"category":"Musical Instruments","name":"Fender Player II Stratocaster","price":899.99},
{"category":"Musical Instruments","name":"Gibson Les Paul Studio","price":1699.99},
{"category":"Musical Instruments","name":"Ibanez RG550 Electric Guitar","price":1199.99},
{"category":"Musical Instruments","name":"PRS SE Custom 24","price":949.99},
{"category":"Musical Instruments","name":"Squier Classic Vibe Telecaster","price":459.99},

{"category":"Musical Instruments","name":"Yamaha F310 Acoustic Guitar","price":199.99},
{"category":"Musical Instruments","name":"Taylor Academy 12","price":699.99},
{"category":"Musical Instruments","name":"Martin D-X2E Acoustic Guitar","price":749.99},
{"category":"Musical Instruments","name":"Epiphone J-45 Studio","price":429.99},
{"category":"Musical Instruments","name":"Cordoba C5 Classical Guitar","price":399.99},

{"category":"Musical Instruments","name":"Yamaha TRBX304 Bass Guitar","price":499.99},
{"category":"Musical Instruments","name":"Ibanez SR300E Bass Guitar","price":429.99},
{"category":"Musical Instruments","name":"Fender Player Precision Bass","price":949.99},
{"category":"Musical Instruments","name":"Sterling StingRay Ray4 Bass","price":449.99},
{"category":"Musical Instruments","name":"Jackson Spectra JS3 Bass","price":399.99},

{"category":"Musical Instruments","name":"Pearl Roadshow Drum Set","price":799.99},
{"category":"Musical Instruments","name":"Yamaha Rydeen Drum Kit","price":749.99},
{"category":"Musical Instruments","name":"Roland TD-17KVX Electronic Drums","price":1799.99},
{"category":"Musical Instruments","name":"Alesis Nitro Max Drum Kit","price":499.99},
{"category":"Musical Instruments","name":"Mapex Tornado Drum Set","price":699.99},

{"category":"Musical Instruments","name":"Yamaha YFL-222 Flute","price":699.99},
{"category":"Musical Instruments","name":"Jean Paul AS-400 Alto Saxophone","price":699.99},
{"category":"Musical Instruments","name":"Yamaha YTR-2330 Trumpet","price":899.99},
{"category":"Musical Instruments","name":"Eastar Bb Clarinet","price":249.99},
{"category":"Musical Instruments","name":"Mendini Student Violin","price":199.99},

{"category":"Musical Instruments","name":"Blue Yeti USB Microphone","price":129.99},
{"category":"Musical Instruments","name":"Shure SM58 Vocal Microphone","price":109.99},
{"category":"Musical Instruments","name":"Rode NT1 Studio Microphone","price":279.99},
{"category":"Musical Instruments","name":"Audio-Technica AT4040","price":299.99},
{"category":"Musical Instruments","name":"AKG P220 Condenser Microphone","price":169.99},

{"category":"Musical Instruments","name":"Behringer Xenyx Q1202USB Mixer","price":149.99},
{"category":"Musical Instruments","name":"Yamaha MG10XU Mixer","price":269.99},
{"category":"Musical Instruments","name":"Focusrite Scarlett 2i2 4th Gen","price":219.99},
{"category":"Musical Instruments","name":"PreSonus AudioBox USB 96","price":129.99},
{"category":"Musical Instruments","name":"Universal Audio Volt 2","price":189.99},

{"category":"Musical Instruments","name":"Boss Katana-50 Guitar Amplifier","price":299.99},
{"category":"Musical Instruments","name":"Fender Mustang LT50 Amplifier","price":249.99},
{"category":"Musical Instruments","name":"Marshall MG30GFX Amplifier","price":329.99},
{"category":"Musical Instruments","name":"Orange Crush 35RT Amplifier","price":319.99},
{"category":"Musical Instruments","name":"VOX Pathfinder 10 Amplifier","price":129.99},

{"category":"Musical Instruments","name":"Korg B2 Digital Piano","price":599.99},
{"category":"Musical Instruments","name":"Roland GO:KEYS 5 Keyboard","price":549.99},
{"category":"Musical Instruments","name":"Novation Launchkey 49 MK4","price":299.99},
{"category":"Musical Instruments","name":"Akai MPK Mini Plus","price":169.99},
{"category":"Musical Instruments","name":"Arturia KeyLab Essential 61 MK3","price":349.99},

# ==========================
# BOOKS & STATIONERY
# ==========================

{"category":"Books & Stationery","name":"A4 Premium Copy Paper 500 Sheets","price":9.99},
{"category":"Books & Stationery","name":"Executive Leather Notebook","price":24.99},
{"category":"Books & Stationery","name":"Spiral Notebook Set","price":14.99},
{"category":"Books & Stationery","name":"Hardcover Daily Planner","price":29.99},
{"category":"Books & Stationery","name":"Academic Year Planner","price":19.99},
{"category":"Books & Stationery","name":"Luxury Fountain Pen","price":79.99},
{"category":"Books & Stationery","name":"Gel Ink Pen Pack","price":12.99},
{"category":"Books & Stationery","name":"Mechanical Pencil Set","price":18.99},
{"category":"Books & Stationery","name":"Permanent Marker Pack","price":16.99},
{"category":"Books & Stationery","name":"Whiteboard Marker Set","price":14.99},
{"category":"Books & Stationery","name":"Desktop Stapler","price":18.99},
{"category":"Books & Stationery","name":"Heavy Duty Hole Punch","price":29.99},
{"category":"Books & Stationery","name":"Paper Cutter Trimmer","price":49.99},
{"category":"Books & Stationery","name":"Desktop Tape Dispenser","price":12.99},
{"category":"Books & Stationery","name":"Clipboard Folder","price":15.99},
{"category":"Books & Stationery","name":"Document Storage Box","price":34.99},
{"category":"Books & Stationery","name":"Expanding File Organizer","price":22.99},
{"category":"Books & Stationery","name":"Magazine File Holder","price":16.99},
{"category":"Books & Stationery","name":"Desktop Letter Tray","price":24.99},
{"category":"Books & Stationery","name":"Mesh Pen Holder","price":11.99},
{"category":"Books & Stationery","name":"Desk Organizer Set","price":39.99},
{"category":"Books & Stationery","name":"Office Scissors","price":10.99},
{"category":"Books & Stationery","name":"Premium Glue Stick Pack","price":8.99},
{"category":"Books & Stationery","name":"Transparent Sticky Notes","price":13.99},
{"category":"Books & Stationery","name":"Color Sticky Note Pack","price":11.99},
{"category":"Books & Stationery","name":"Business Card Holder","price":19.99},
{"category":"Books & Stationery","name":"Desktop Calendar","price":17.99},
{"category":"Books & Stationery","name":"Book Stand","price":32.99},
{"category":"Books & Stationery","name":"Reading Lamp","price":34.99},
{"category":"Books & Stationery","name":"Bookends Pair","price":29.99},
{"category":"Books & Stationery","name":"Student Geometry Set","price":14.99},
{"category":"Books & Stationery","name":"Scientific Calculator","price":39.99},
{"category":"Books & Stationery","name":"Financial Calculator","price":59.99},
{"category":"Books & Stationery","name":"Drawing Compass Set","price":21.99},
{"category":"Books & Stationery","name":"Architect Scale Ruler","price":17.99},
{"category":"Books & Stationery","name":"Premium Sketchbook A4","price":19.99},
{"category":"Books & Stationery","name":"Watercolor Paper Pad","price":24.99},
{"category":"Books & Stationery","name":"Professional Colored Pencil Set","price":44.99},
{"category":"Books & Stationery","name":"Artist Acrylic Paint Set","price":54.99},
{"category":"Books & Stationery","name":"Canvas Panel Pack","price":32.99},
{"category":"Books & Stationery","name":"Portable Easel Stand","price":79.99},
{"category":"Books & Stationery","name":"Premium Paint Brush Set","price":27.99},
{"category":"Books & Stationery","name":"Calligraphy Pen Kit","price":36.99},
{"category":"Books & Stationery","name":"Premium Journal Diary","price":28.99},
{"category":"Books & Stationery","name":"Luxury Desk Pad","price":42.99},
{"category":"Books & Stationery","name":"Desktop File Cabinet","price":89.99},
{"category":"Books & Stationery","name":"Office Storage Basket","price":24.99},
{"category":"Books & Stationery","name":"Premium Certificate Frame","price":49.99},
{"category":"Books & Stationery","name":"Portable Presentation Folder","price":26.99},
{"category":"Books & Stationery","name":"Professional Resume Portfolio","price":39.99},


# ==========================
# SECURITY & SURVEILLANCE
# ==========================

{"category":"Security & Surveillance","name":"4 Channel DVR Security System","price":249.99},
{"category":"Security & Surveillance","name":"8 Channel NVR Security System","price":499.99},
{"category":"Security & Surveillance","name":"4K Outdoor Bullet Camera","price":129.99},
{"category":"Security & Surveillance","name":"4K Indoor Dome Camera","price":119.99},
{"category":"Security & Surveillance","name":"WiFi Smart Security Camera","price":79.99},
{"category":"Security & Surveillance","name":"Wireless Video Doorbell Camera","price":169.99},
{"category":"Security & Surveillance","name":"Smart Motion Sensor","price":34.99},
{"category":"Security & Surveillance","name":"Door & Window Alarm Sensor","price":29.99},
{"category":"Security & Surveillance","name":"Smart Smoke Detector","price":49.99},
{"category":"Security & Surveillance","name":"Carbon Monoxide Detector","price":54.99},

{"category":"Security & Surveillance","name":"Smart Water Leak Sensor","price":39.99},
{"category":"Security & Surveillance","name":"Glass Break Sensor","price":44.99},
{"category":"Security & Surveillance","name":"Outdoor PIR Motion Detector","price":59.99},
{"category":"Security & Surveillance","name":"Biometric Fingerprint Door Lock","price":299.99},
{"category":"Security & Surveillance","name":"Digital Keypad Door Lock","price":179.99},
{"category":"Security & Surveillance","name":"RFID Smart Door Lock","price":249.99},
{"category":"Security & Surveillance","name":"Electronic Hotel Door Lock","price":199.99},
{"category":"Security & Surveillance","name":"Fireproof Home Safe","price":229.99},
{"category":"Security & Surveillance","name":"Fingerprint Security Safe","price":399.99},
{"category":"Security & Surveillance","name":"Cash Deposit Safe","price":349.99},

{"category":"Security & Surveillance","name":"Document Fireproof Box","price":69.99},
{"category":"Security & Surveillance","name":"Wireless Alarm Siren","price":39.99},
{"category":"Security & Surveillance","name":"GSM Home Alarm Panel","price":149.99},
{"category":"Security & Surveillance","name":"Home Security Control Panel","price":249.99},
{"category":"Security & Surveillance","name":"Security Camera Power Supply","price":59.99},
{"category":"Security & Surveillance","name":"1000VA UPS Backup","price":159.99},
{"category":"Security & Surveillance","name":"2000VA UPS Backup","price":299.99},
{"category":"Security & Surveillance","name":"Outdoor CCTV Junction Box","price":19.99},
{"category":"Security & Surveillance","name":"Security Camera Mount Bracket","price":24.99},
{"category":"Security & Surveillance","name":"Coaxial CCTV Cable Kit","price":39.99},

{"category":"Security & Surveillance","name":"Cat6 Network Cable 100m","price":59.99},
{"category":"Security & Surveillance","name":"PoE Network Switch 8-Port","price":139.99},
{"category":"Security & Surveillance","name":"PoE Injector Adapter","price":29.99},
{"category":"Security & Surveillance","name":"Video Intercom Monitor","price":279.99},
{"category":"Security & Surveillance","name":"Apartment Video Intercom Kit","price":449.99},
{"category":"Security & Surveillance","name":"Wireless Driveway Alarm","price":69.99},
{"category":"Security & Surveillance","name":"Outdoor Floodlight Camera","price":159.99},
{"category":"Security & Surveillance","name":"AI Face Recognition Camera","price":499.99},
{"category":"Security & Surveillance","name":"PTZ Security Camera","price":399.99},
{"category":"Security & Surveillance","name":"Night Vision CCTV Camera","price":149.99},

{"category":"Security & Surveillance","name":"Body Worn Security Camera","price":249.99},
{"category":"Security & Surveillance","name":"Metal Detector Hand Scanner","price":79.99},
{"category":"Security & Surveillance","name":"Walk Through Metal Detector","price":1299.99},
{"category":"Security & Surveillance","name":"Access Control Card Reader","price":89.99},
{"category":"Security & Surveillance","name":"Biometric Time Attendance Machine","price":249.99},
{"category":"Security & Surveillance","name":"Visitor Management Kiosk","price":799.99},
{"category":"Security & Surveillance","name":"Electric Gate Controller","price":349.99},
{"category":"Security & Surveillance","name":"Automatic Gate Motor Kit","price":999.99},
{"category":"Security & Surveillance","name":"Parking Barrier Gate","price":1499.99},
{"category":"Security & Surveillance","name":"Emergency Exit Alarm","price":69.99},



# ==========================
# FITNESS EQUIPMENT
# ==========================

{"category":"Fitness Equipment","name":"Commercial Treadmill","price":1899.99},
{"category":"Fitness Equipment","name":"Folding Electric Treadmill","price":899.99},
{"category":"Fitness Equipment","name":"Exercise Bike","price":699.99},
{"category":"Fitness Equipment","name":"Indoor Cycling Bike","price":799.99},
{"category":"Fitness Equipment","name":"Rowing Machine","price":999.99},
{"category":"Fitness Equipment","name":"Elliptical Trainer","price":1199.99},
{"category":"Fitness Equipment","name":"Smith Machine","price":2499.99},
{"category":"Fitness Equipment","name":"Functional Trainer","price":2899.99},
{"category":"Fitness Equipment","name":"Power Rack","price":899.99},
{"category":"Fitness Equipment","name":"Half Squat Rack","price":649.99},

{"category":"Fitness Equipment","name":"Olympic Weight Plate Set","price":499.99},
{"category":"Fitness Equipment","name":"Rubber Bumper Plates","price":399.99},
{"category":"Fitness Equipment","name":"Adjustable Weight Bench","price":299.99},
{"category":"Fitness Equipment","name":"Flat Utility Bench","price":179.99},
{"category":"Fitness Equipment","name":"Cable Pulley Machine","price":799.99},
{"category":"Fitness Equipment","name":"Lat Pulldown Machine","price":999.99},
{"category":"Fitness Equipment","name":"Leg Press Machine","price":1899.99},
{"category":"Fitness Equipment","name":"Hack Squat Machine","price":1699.99},
{"category":"Fitness Equipment","name":"Leg Extension Machine","price":1099.99},
{"category":"Fitness Equipment","name":"Seated Leg Curl Machine","price":1199.99},

{"category":"Fitness Equipment","name":"Chest Press Machine","price":1399.99},
{"category":"Fitness Equipment","name":"Shoulder Press Machine","price":1399.99},
{"category":"Fitness Equipment","name":"Pec Deck Machine","price":1499.99},
{"category":"Fitness Equipment","name":"Assisted Dip Station","price":899.99},
{"category":"Fitness Equipment","name":"Pull Up Station","price":349.99},
{"category":"Fitness Equipment","name":"Battle Rope 15m","price":129.99},
{"category":"Fitness Equipment","name":"Suspension Trainer Kit","price":99.99},
{"category":"Fitness Equipment","name":"Foam Roller","price":39.99},
{"category":"Fitness Equipment","name":"Massage Roller Stick","price":24.99},
{"category":"Fitness Equipment","name":"Ab Roller Wheel","price":29.99},

{"category":"Fitness Equipment","name":"Push Up Board","price":34.99},
{"category":"Fitness Equipment","name":"Weighted Jump Rope","price":24.99},
{"category":"Fitness Equipment","name":"Speed Agility Ladder","price":39.99},
{"category":"Fitness Equipment","name":"Medicine Ball 10kg","price":69.99},
{"category":"Fitness Equipment","name":"Wall Ball 12kg","price":89.99},
{"category":"Fitness Equipment","name":"Slam Ball 15kg","price":79.99},
{"category":"Fitness Equipment","name":"Balance Trainer Ball","price":149.99},
{"category":"Fitness Equipment","name":"Resistance Tube Set","price":34.99},
{"category":"Fitness Equipment","name":"Pilates Ring","price":29.99},
{"category":"Fitness Equipment","name":"Yoga Wheel","price":44.99},

{"category":"Fitness Equipment","name":"Gymnastics Rings","price":59.99},
{"category":"Fitness Equipment","name":"Weighted Vest 20kg","price":149.99},
{"category":"Fitness Equipment","name":"Grip Strength Trainer","price":24.99},
{"category":"Fitness Equipment","name":"Hand Grip Exerciser Set","price":19.99},
{"category":"Fitness Equipment","name":"Recovery Stretch Strap","price":18.99},
{"category":"Fitness Equipment","name":"Gym Timer Clock","price":199.99},
{"category":"Fitness Equipment","name":"Heart Rate Chest Strap","price":79.99},
{"category":"Fitness Equipment","name":"Fitness Mirror Display","price":1499.99},
{"category":"Fitness Equipment","name":"Commercial Gym Flooring Tiles","price":299.99},
{"category":"Fitness Equipment","name":"Gym Equipment Storage Rack","price":249.99},



# ==========================
# FURNITURE
# ==========================

{"category":"Furniture","name":"Modern L-Shaped Sofa","price":1599.99},
{"category":"Furniture","name":"Luxury Velvet Sofa","price":1899.99},
{"category":"Furniture","name":"Solid Wood Coffee Table","price":349.99},
{"category":"Furniture","name":"Marble Top Coffee Table","price":499.99},
{"category":"Furniture","name":"Glass Center Table","price":279.99},
{"category":"Furniture","name":"6-Seater Dining Table Set","price":1299.99},
{"category":"Furniture","name":"8-Seater Dining Table Set","price":1799.99},
{"category":"Furniture","name":"Oak Dining Chair","price":149.99},
{"category":"Furniture","name":"King Size Bed Frame","price":999.99},
{"category":"Furniture","name":"Queen Size Bed Frame","price":849.99},

{"category":"Furniture","name":"Luxury Mattress 12 Inch","price":799.99},
{"category":"Furniture","name":"Memory Foam Mattress","price":699.99},
{"category":"Furniture","name":"Wooden Nightstand","price":179.99},
{"category":"Furniture","name":"3 Door Wardrobe","price":899.99},
{"category":"Furniture","name":"Sliding Door Wardrobe","price":1199.99},
{"category":"Furniture","name":"Wooden Chest of Drawers","price":499.99},
{"category":"Furniture","name":"TV Entertainment Stand","price":399.99},
{"category":"Furniture","name":"Corner TV Cabinet","price":349.99},
{"category":"Furniture","name":"Bookshelf Cabinet","price":299.99},
{"category":"Furniture","name":"Display Glass Cabinet","price":799.99},

{"category":"Furniture","name":"Luxury Recliner Chair","price":899.99},
{"category":"Furniture","name":"Accent Lounge Chair","price":429.99},
{"category":"Furniture","name":"Fabric Ottoman","price":159.99},
{"category":"Furniture","name":"Storage Ottoman Bench","price":249.99},
{"category":"Furniture","name":"Wooden Shoe Cabinet","price":379.99},
{"category":"Furniture","name":"Console Entry Table","price":329.99},
{"category":"Furniture","name":"Hallway Storage Bench","price":289.99},
{"category":"Furniture","name":"Wall Mounted Floating Shelf","price":69.99},
{"category":"Furniture","name":"Wooden Corner Shelf","price":129.99},
{"category":"Furniture","name":"Adjustable Computer Desk","price":399.99},

{"category":"Furniture","name":"Gaming Computer Desk","price":449.99},
{"category":"Furniture","name":"Executive Office Table","price":999.99},
{"category":"Furniture","name":"Reception Counter Desk","price":1499.99},
{"category":"Furniture","name":"Wooden Filing Cabinet","price":349.99},
{"category":"Furniture","name":"4 Shelf Bookcase","price":219.99},
{"category":"Furniture","name":"Metal Storage Rack","price":259.99},
{"category":"Furniture","name":"Kitchen Pantry Cabinet","price":649.99},
{"category":"Furniture","name":"Bathroom Storage Cabinet","price":229.99},
{"category":"Furniture","name":"Balcony Bistro Table Set","price":399.99},
{"category":"Furniture","name":"Outdoor Patio Sofa Set","price":1999.99},

{"category":"Furniture","name":"Garden Bench","price":349.99},
{"category":"Furniture","name":"Picnic Dining Table","price":699.99},
{"category":"Furniture","name":"Kids Study Desk","price":249.99},
{"category":"Furniture","name":"Kids Bookshelf","price":179.99},
{"category":"Furniture","name":"Baby Changing Table","price":299.99},
{"category":"Furniture","name":"Rolling Kitchen Island","price":549.99},
{"category":"Furniture","name":"Bar Stool Set of 2","price":279.99},
{"category":"Furniture","name":"Wooden Wine Rack","price":189.99},
{"category":"Furniture","name":"Decorative Wall Mirror","price":249.99},
{"category":"Furniture","name":"Bedroom Vanity Table","price":699.99},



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



