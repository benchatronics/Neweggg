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
    "commercial-grade",
    "industry-leading",
    "next-generation",
    "high-capacity",
    "precision-engineered",
    "versatile",
    "energy-efficient",
    "smart",
    "luxurious",
    "heavy-duty",
    "compact",
    "portable",
    "high-tech",
    "user-friendly",
    "ergonomic",
    "rugged",
    "state-of-the-art",
    "premium-quality",
    "dependable",
    "best-in-class",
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

    "Industrial Equipment": [
        "heavy-duty construction",
        "industrial-grade performance",
        "continuous operation",
        "high load capacity",
        "precision engineering",
        "workplace efficiency",
    ],

    "Lab Equipment": [
        "laboratory-grade accuracy",
        "scientific precision",
        "research applications",
        "high measurement accuracy",
        "easy calibration",
        "professional laboratory use",
    ],

    "Restaurant Equipment": [
        "commercial kitchen performance",
        "food-safe construction",
        "high-capacity operation",
        "easy cleaning",
        "restaurant-grade durability",
        "energy-efficient operation",
    ],

    "Agriculture": [
        "rugged outdoor performance",
        "farm productivity",
        "fuel-efficient operation",
        "reliable field performance",
        "easy maintenance",
        "high harvesting efficiency",
    ],

    "Marine": [
        "marine-grade construction",
        "saltwater resistance",
        "weatherproof design",
        "water-resistant materials",
        "long-lasting durability",
        "reliable navigation",
    ],

    "Beauty Salon Equipment": [
        "professional salon performance",
        "client comfort",
        "modern salon styling",
        "easy maintenance",
        "ergonomic operation",
    ],

    "Bakery Equipment": [
        "commercial baking performance",
        "consistent heating",
        "food-grade materials",
        "high-volume production",
        "easy cleaning",
    ],

    "Car Accessories": [
        "easy installation",
        "vehicle compatibility",
        "daily driving convenience",
        "durable automotive materials",
        "improved driving experience",
    ],

    "Power Equipment": [
        "stable power output",
        "industrial reliability",
        "high efficiency",
        "backup power protection",
        "long operating life",
    ],

    "Hotel Supplies": [
        "hospitality-grade quality",
        "guest convenience",
        "luxury presentation",
        "commercial durability",
        "professional hospitality use",
    ],

    "School Supplies": [
        "student-friendly design",
        "daily classroom use",
        "durable construction",
        "easy organization",
        "educational support",
    ],

    "Camping & Hiking": [
        "outdoor durability",
        "lightweight portability",
        "weather-resistant materials",
        "adventure-ready performance",
        "easy transportation",
    ],

    "Baby Care": [
        "baby-safe materials",
        "parent-friendly design",
        "comfortable everyday use",
        "gentle protection",
        "easy cleaning",
    ],

    "Smart Gadgets": [
        "AI-powered functionality",
        "wireless convenience",
        "smart connectivity",
        "modern technology",
        "compact portability",
    ],

    "Home Decor": [
        "stylish appearance",
        "modern interior design",
        "decorative elegance",
        "premium craftsmanship",
        "durable finish",
    ],

    "Cleaning Supplies": [
        "powerful cleaning performance",
        "easy maintenance",
        "professional cleaning results",
        "durable construction",
        "time-saving operation",
    ],

    "Lighting": [
        "energy-efficient illumination",
        "long-lasting LED technology",
        "modern lighting design",
        "adjustable brightness",
        "reliable performance",
    ],

    "Travel": [
        "lightweight construction",
        "travel-friendly design",
        "durable materials",
        "organized storage",
        "easy portability",
    ],

    "Pet Supplies": [
        "pet-friendly design",
        "durable materials",
        "comfortable everyday use",
        "easy maintenance",
        "daily pet care",
    ],

    "Bathroom": [
        "water-resistant construction",
        "modern bathroom styling",
        "space-saving design",
        "easy installation",
        "daily convenience",
    ],

    "Party Supplies": [
        "vibrant celebration design",
        "easy event setup",
        "professional decoration",
        "reusable materials",
        "memorable party experience",
    ],
}

# =====================================================
# ADD YOUR PRODUCTS HERE
# =====================================================

PRODUCTS = [

# ==========================
# BEAUTY SALON EQUIPMENT
# ==========================

{"category":"Beauty Salon Equipment","name":"Professional Barber Chair","price":899.99},
{"category":"Beauty Salon Equipment","name":"Salon Shampoo Backwash Unit","price":1299.99},
{"category":"Beauty Salon Equipment","name":"Professional Hair Steamer","price":349.99},
{"category":"Beauty Salon Equipment","name":"Salon Styling Station","price":499.99},
{"category":"Beauty Salon Equipment","name":"LED Makeup Vanity Mirror","price":249.99},
{"category":"Beauty Salon Equipment","name":"Professional Nail Dust Collector","price":169.99},
{"category":"Beauty Salon Equipment","name":"Electric Facial Steamer","price":199.99},
{"category":"Beauty Salon Equipment","name":"Professional Wax Heater","price":69.99},
{"category":"Beauty Salon Equipment","name":"Salon Rolling Trolley Cart","price":129.99},
{"category":"Beauty Salon Equipment","name":"Hydraulic Salon Stool","price":149.99},

# ==========================
# BAKERY EQUIPMENT
# ==========================

{"category":"Bakery Equipment","name":"Commercial Bread Oven","price":3499.99},
{"category":"Bakery Equipment","name":"Planetary Dough Mixer","price":1899.99},
{"category":"Bakery Equipment","name":"Commercial Dough Sheeter","price":2499.99},
{"category":"Bakery Equipment","name":"Bakery Proofing Cabinet","price":1599.99},
{"category":"Bakery Equipment","name":"Commercial Cake Display Fridge","price":2299.99},
{"category":"Bakery Equipment","name":"Bread Slicing Machine","price":899.99},
{"category":"Bakery Equipment","name":"Commercial Cookie Depositor","price":1699.99},
{"category":"Bakery Equipment","name":"Commercial Spiral Mixer","price":2199.99},
{"category":"Bakery Equipment","name":"Bakery Cooling Rack","price":299.99},
{"category":"Bakery Equipment","name":"Commercial Cake Turner","price":159.99},

# ==========================
# CAR ACCESSORIES
# ==========================

{"category":"Car Accessories","name":"Portable Car Refrigerator","price":349.99},
{"category":"Car Accessories","name":"Wireless Car Vacuum Cleaner","price":89.99},
{"category":"Car Accessories","name":"Car Jump Starter Power Bank","price":149.99},
{"category":"Car Accessories","name":"Digital Tire Inflator","price":79.99},
{"category":"Car Accessories","name":"Car Seat Organizer","price":34.99},
{"category":"Car Accessories","name":"Car Roof Cargo Box","price":699.99},
{"category":"Car Accessories","name":"Universal Roof Rack","price":249.99},
{"category":"Car Accessories","name":"Rear View Dash Camera","price":179.99},
{"category":"Car Accessories","name":"Portable Car Air Purifier","price":69.99},
{"category":"Car Accessories","name":"Wireless OBD2 Scanner","price":99.99},

# ==========================
# POWER EQUIPMENT
# ==========================

{"category":"Power Equipment","name":"Portable Diesel Generator 8kVA","price":2499.99},
{"category":"Power Equipment","name":"Portable Petrol Generator 5kVA","price":1199.99},
{"category":"Power Equipment","name":"Inverter Generator 3.5kVA","price":1499.99},
{"category":"Power Equipment","name":"Solar Inverter 5kW","price":1899.99},
{"category":"Power Equipment","name":"Lithium Solar Battery 10kWh","price":3999.99},
{"category":"Power Equipment","name":"Solar Charge Controller MPPT","price":299.99},
{"category":"Power Equipment","name":"Automatic Voltage Regulator","price":199.99},
{"category":"Power Equipment","name":"Portable Power Distribution Box","price":499.99},
{"category":"Power Equipment","name":"Industrial Battery Charger","price":699.99},
{"category":"Power Equipment","name":"Portable Welding Generator","price":2899.99},

# ==========================
# HOTEL SUPPLIES
# ==========================

{"category":"Hotel Supplies","name":"Hotel Luggage Trolley","price":699.99},
{"category":"Hotel Supplies","name":"Electronic Hotel Room Safe","price":249.99},
{"category":"Hotel Supplies","name":"Commercial Housekeeping Cart","price":599.99},
{"category":"Hotel Supplies","name":"Hotel Mini Refrigerator","price":349.99},
{"category":"Hotel Supplies","name":"Hotel Key Card Encoder","price":499.99},
{"category":"Hotel Supplies","name":"Commercial Linen Cart","price":399.99},
{"category":"Hotel Supplies","name":"Hotel Room Service Trolley","price":649.99},
{"category":"Hotel Supplies","name":"Luxury Hotel Bathrobe Set","price":129.99},
{"category":"Hotel Supplies","name":"Hotel Door Number Sign Set","price":59.99},
{"category":"Hotel Supplies","name":"Commercial Laundry Cart","price":349.99},

# ==========================
# INDUSTRIAL EQUIPMENT
# ==========================

{"category":"Industrial Equipment","name":"Air Compressor 100L","price":899.99},
{"category":"Industrial Equipment","name":"Industrial Air Dryer","price":1199.99},
{"category":"Industrial Equipment","name":"Hydraulic Press 20 Ton","price":1499.99},
{"category":"Industrial Equipment","name":"Electric Chain Hoist 2 Ton","price":899.99},
{"category":"Industrial Equipment","name":"Manual Pallet Jack","price":499.99},
{"category":"Industrial Equipment","name":"Electric Pallet Truck","price":2999.99},
{"category":"Industrial Equipment","name":"Forklift Safety Cage","price":899.99},
{"category":"Industrial Equipment","name":"Industrial Workbench","price":599.99},
{"category":"Industrial Equipment","name":"Heavy Duty Storage Shelving","price":399.99},
{"category":"Industrial Equipment","name":"Industrial Tool Cabinet","price":699.99},

# ==========================
# LAB EQUIPMENT
# ==========================

{"category":"Lab Equipment","name":"Digital Laboratory Microscope","price":799.99},
{"category":"Lab Equipment","name":"Laboratory Centrifuge","price":1299.99},
{"category":"Lab Equipment","name":"Digital Laboratory Balance","price":599.99},
{"category":"Lab Equipment","name":"Magnetic Stirrer Hot Plate","price":249.99},
{"category":"Lab Equipment","name":"Laboratory Incubator","price":1499.99},
{"category":"Lab Equipment","name":"Laboratory Water Bath","price":499.99},
{"category":"Lab Equipment","name":"Laboratory pH Meter","price":199.99},
{"category":"Lab Equipment","name":"Digital Refractometer","price":299.99},
{"category":"Lab Equipment","name":"Laboratory Pipette Set","price":179.99},
{"category":"Lab Equipment","name":"Glass Beaker Set","price":69.99},

# ==========================
# RESTAURANT EQUIPMENT
# ==========================

{"category":"Restaurant Equipment","name":"Commercial Pizza Oven","price":2499.99},
{"category":"Restaurant Equipment","name":"Commercial Meat Grinder","price":899.99},
{"category":"Restaurant Equipment","name":"Commercial Dough Mixer","price":1699.99},
{"category":"Restaurant Equipment","name":"Commercial Juice Dispenser","price":399.99},
{"category":"Restaurant Equipment","name":"Commercial Ice Maker","price":1299.99},
{"category":"Restaurant Equipment","name":"Commercial Display Fridge","price":1899.99},
{"category":"Restaurant Equipment","name":"Commercial Shawarma Machine","price":999.99},
{"category":"Restaurant Equipment","name":"Commercial Popcorn Machine","price":499.99},
{"category":"Restaurant Equipment","name":"Commercial Cotton Candy Machine","price":599.99},
{"category":"Restaurant Equipment","name":"Commercial Waffle Maker","price":449.99},

# ==========================
# AGRICULTURE
# ==========================

{"category":"Agriculture","name":"Petrol Water Pump","price":699.99},
{"category":"Agriculture","name":"Motorized Knapsack Sprayer","price":299.99},
{"category":"Agriculture","name":"Seed Planting Machine","price":1499.99},
{"category":"Agriculture","name":"Mini Power Tiller","price":2299.99},
{"category":"Agriculture","name":"Grain Moisture Meter","price":249.99},
{"category":"Agriculture","name":"Electric Corn Sheller","price":899.99},
{"category":"Agriculture","name":"Rice Milling Machine","price":4999.99},
{"category":"Agriculture","name":"Feed Pellet Machine","price":1799.99},
{"category":"Agriculture","name":"Solar Water Pump Kit","price":2199.99},
{"category":"Agriculture","name":"Portable Milking Machine","price":999.99},

# ==========================
# MARINE
# ==========================

{"category":"Marine","name":"Inflatable Rescue Boat","price":3999.99},
{"category":"Marine","name":"Electric Outboard Motor","price":1899.99},
{"category":"Marine","name":"Marine GPS Navigator","price":799.99},
{"category":"Marine","name":"Fish Finder Sonar","price":699.99},
{"category":"Marine","name":"Marine VHF Radio","price":399.99},
{"category":"Marine","name":"Boat Anchor Kit","price":199.99},
{"category":"Marine","name":"Boat Safety Life Jacket","price":79.99},
{"category":"Marine","name":"Waterproof Dry Storage Box","price":89.99},
{"category":"Marine","name":"Marine Compass","price":149.99},
{"category":"Marine","name":"Boat Steering Wheel Kit","price":299.99},


# ==========================
# PHOTOGRAPHY ACCESSORIES
# ==========================

{"category":"Photography Accessories","name":"Carbon Fiber Camera Tripod","price":249.99},
{"category":"Photography Accessories","name":"Professional Camera Monopod","price":129.99},
{"category":"Photography Accessories","name":"Camera Sling Bag","price":79.99},
{"category":"Photography Accessories","name":"Professional Camera Backpack","price":159.99},
{"category":"Photography Accessories","name":"Portable LED Video Light","price":119.99},
{"category":"Photography Accessories","name":"Wireless Camera Remote","price":39.99},
{"category":"Photography Accessories","name":"Camera Cleaning Kit Deluxe","price":34.99},
{"category":"Photography Accessories","name":"128GB CFexpress Memory Card","price":199.99},
{"category":"Photography Accessories","name":"Camera Battery Grip","price":169.99},
{"category":"Photography Accessories","name":"Photography Reflector Kit","price":69.99},

# ==========================
# SMART CLASSROOM
# ==========================

{"category":"Smart Classroom","name":"Interactive Smart Whiteboard 75 Inch","price":3299.99},
{"category":"Smart Classroom","name":"Classroom Document Camera","price":499.99},
{"category":"Smart Classroom","name":"Wireless Classroom Microphone","price":249.99},
{"category":"Smart Classroom","name":"Student Response Clicker Set","price":399.99},
{"category":"Smart Classroom","name":"Digital Classroom Timer","price":69.99},
{"category":"Smart Classroom","name":"Portable Classroom Speaker","price":149.99},
{"category":"Smart Classroom","name":"Educational Coding Robot","price":299.99},
{"category":"Smart Classroom","name":"STEM Robotics Kit","price":249.99},
{"category":"Smart Classroom","name":"Digital Attendance Scanner","price":599.99},
{"category":"Smart Classroom","name":"Interactive Learning Tablet","price":349.99},

# ==========================
# BARBER SUPPLIES
# ==========================

{"category":"Barber Supplies","name":"Professional Hair Clipper","price":179.99},
{"category":"Barber Supplies","name":"Cordless Hair Trimmer","price":129.99},
{"category":"Barber Supplies","name":"Professional Barber Cape","price":24.99},
{"category":"Barber Supplies","name":"Barber Tool Organizer","price":59.99},
{"category":"Barber Supplies","name":"Professional Hair Dryer","price":149.99},
{"category":"Barber Supplies","name":"Straight Razor Kit","price":69.99},
{"category":"Barber Supplies","name":"Barber Neck Duster","price":19.99},
{"category":"Barber Supplies","name":"Clipper Blade Set","price":39.99},
{"category":"Barber Supplies","name":"Professional Barber Mirror","price":89.99},
{"category":"Barber Supplies","name":"Hair Cutting Comb Set","price":29.99},

# ==========================
# FIRE SAFETY
# ==========================

{"category":"Fire Safety","name":"Fire Extinguisher 6kg","price":79.99},
{"category":"Fire Safety","name":"Fire Blanket","price":39.99},
{"category":"Fire Safety","name":"Emergency Escape Ladder","price":149.99},
{"category":"Fire Safety","name":"Fire Hose Reel","price":499.99},
{"category":"Fire Safety","name":"Emergency Exit Sign LED","price":69.99},
{"category":"Fire Safety","name":"Fire Alarm Bell","price":59.99},
{"category":"Fire Safety","name":"Fire Hydrant Valve","price":99.99},
{"category":"Fire Safety","name":"Fire Resistant Gloves","price":49.99},
{"category":"Fire Safety","name":"Emergency Fire Axe","price":79.99},
{"category":"Fire Safety","name":"Fire Equipment Cabinet","price":299.99},

# ==========================
# PACKAGING SUPPLIES
# ==========================

{"category":"Packaging Supplies","name":"Industrial Tape Dispenser","price":49.99},
{"category":"Packaging Supplies","name":"Heavy Duty Packaging Tape Pack","price":24.99},
{"category":"Packaging Supplies","name":"Bubble Wrap Roll","price":59.99},
{"category":"Packaging Supplies","name":"Stretch Film Roll","price":39.99},
{"category":"Packaging Supplies","name":"Corrugated Shipping Box Pack","price":79.99},
{"category":"Packaging Supplies","name":"Thermal Shipping Label Roll","price":29.99},
{"category":"Packaging Supplies","name":"Portable Label Printer","price":169.99},
{"category":"Packaging Supplies","name":"Industrial Heat Shrink Gun","price":129.99},
{"category":"Packaging Supplies","name":"Carton Strapping Machine","price":899.99},
{"category":"Packaging Supplies","name":"Automatic Vacuum Packaging Machine","price":1599.99},



# ==========================
# DENTAL EQUIPMENT
# ==========================

{"category":"Dental Equipment","name":"Portable Dental Chair","price":2499.99},
{"category":"Dental Equipment","name":"Dental LED Curing Light","price":299.99},
{"category":"Dental Equipment","name":"Ultrasonic Dental Scaler","price":499.99},
{"category":"Dental Equipment","name":"Dental Air Compressor","price":1499.99},
{"category":"Dental Equipment","name":"Dental X-Ray Viewer","price":399.99},
{"category":"Dental Equipment","name":"Dental Instrument Sterilizer","price":699.99},
{"category":"Dental Equipment","name":"Dental Instrument Kit","price":229.99},
{"category":"Dental Equipment","name":"Dental Mobile Cabinet","price":899.99},
{"category":"Dental Equipment","name":"Dental LED Examination Light","price":549.99},
{"category":"Dental Equipment","name":"Dental Suction Unit","price":1299.99},

# ==========================
# COFFEE SHOP EQUIPMENT
# ==========================

{"category":"Coffee Shop Equipment","name":"Commercial Espresso Machine","price":3999.99},
{"category":"Coffee Shop Equipment","name":"Commercial Coffee Grinder","price":1299.99},
{"category":"Coffee Shop Equipment","name":"Coffee Bean Roaster","price":2999.99},
{"category":"Coffee Shop Equipment","name":"Commercial Milk Frother","price":699.99},
{"category":"Coffee Shop Equipment","name":"Coffee Knock Box","price":49.99},
{"category":"Coffee Shop Equipment","name":"Coffee Tamper Set","price":39.99},
{"category":"Coffee Shop Equipment","name":"Commercial Blender","price":499.99},
{"category":"Coffee Shop Equipment","name":"Cold Brew Coffee Maker","price":199.99},
{"category":"Coffee Shop Equipment","name":"Coffee Syrup Display Rack","price":129.99},
{"category":"Coffee Shop Equipment","name":"Commercial Beverage Dispenser","price":699.99},

# ==========================
# LIVESTOCK EQUIPMENT
# ==========================

{"category":"Livestock Equipment","name":"Automatic Poultry Feeder","price":299.99},
{"category":"Livestock Equipment","name":"Automatic Poultry Drinker","price":199.99},
{"category":"Livestock Equipment","name":"Egg Incubator 128 Eggs","price":699.99},
{"category":"Livestock Equipment","name":"Electric Sheep Shearing Machine","price":349.99},
{"category":"Livestock Equipment","name":"Livestock Weighing Scale","price":1199.99},
{"category":"Livestock Equipment","name":"Chicken Brooder Heater","price":249.99},
{"category":"Livestock Equipment","name":"Animal Ear Tag Applicator","price":69.99},
{"category":"Livestock Equipment","name":"Livestock Feeding Trough","price":179.99},
{"category":"Livestock Equipment","name":"Cattle Water Trough","price":229.99},
{"category":"Livestock Equipment","name":"Electric Fence Energizer","price":499.99},

# ==========================
# PRINTING EQUIPMENT
# ==========================

{"category":"Printing Equipment","name":"Large Format Plotter Printer","price":4999.99},
{"category":"Printing Equipment","name":"Vinyl Cutting Plotter","price":1599.99},
{"category":"Printing Equipment","name":"Heat Press Machine 15x15","price":499.99},
{"category":"Printing Equipment","name":"Mug Heat Press Machine","price":299.99},
{"category":"Printing Equipment","name":"Cap Heat Press Machine","price":249.99},
{"category":"Printing Equipment","name":"Sublimation Printer","price":999.99},
{"category":"Printing Equipment","name":"Laminating Machine A3","price":199.99},
{"category":"Printing Equipment","name":"Electric Paper Creasing Machine","price":699.99},
{"category":"Printing Equipment","name":"Book Binding Machine","price":349.99},
{"category":"Printing Equipment","name":"Industrial Label Printer","price":799.99},

# ==========================
# REFRIGERATION
# ==========================

{"category":"Refrigeration","name":"Commercial Chest Freezer","price":1499.99},
{"category":"Refrigeration","name":"Glass Door Beverage Cooler","price":1899.99},
{"category":"Refrigeration","name":"Commercial Ice Cream Freezer","price":1699.99},
{"category":"Refrigeration","name":"Walk-In Cold Room Panel","price":6999.99},
{"category":"Refrigeration","name":"Commercial Blast Chiller","price":3999.99},
{"category":"Refrigeration","name":"Undercounter Refrigerator","price":1199.99},
{"category":"Refrigeration","name":"Display Cake Refrigerator","price":2499.99},
{"category":"Refrigeration","name":"Commercial Wine Cooler","price":1499.99},
{"category":"Refrigeration","name":"Double Door Upright Freezer","price":2899.99},
{"category":"Refrigeration","name":"Mini Display Beverage Fridge","price":699.99},


# ==========================
# PHARMACY EQUIPMENT
# ==========================

{"category":"Pharmacy Equipment","name":"Automatic Tablet Counter","price":2499.99},
{"category":"Pharmacy Equipment","name":"Prescription Label Printer","price":699.99},
{"category":"Pharmacy Equipment","name":"Medicine Dispensing Cabinet","price":1799.99},
{"category":"Pharmacy Equipment","name":"Pharmacy Refrigerator","price":1499.99},
{"category":"Pharmacy Equipment","name":"Digital Pill Counter","price":899.99},
{"category":"Pharmacy Equipment","name":"Medicine Storage Shelf","price":349.99},
{"category":"Pharmacy Equipment","name":"Medicine Trolley","price":399.99},
{"category":"Pharmacy Equipment","name":"Electronic Prescription Scanner","price":599.99},
{"category":"Pharmacy Equipment","name":"Controlled Drug Safe","price":1299.99},
{"category":"Pharmacy Equipment","name":"Capsule Filling Machine","price":2899.99},

# ==========================
# LAUNDRY EQUIPMENT
# ==========================

{"category":"Laundry Equipment","name":"Commercial Washing Machine","price":3299.99},
{"category":"Laundry Equipment","name":"Commercial Tumble Dryer","price":2999.99},
{"category":"Laundry Equipment","name":"Industrial Garment Press","price":1199.99},
{"category":"Laundry Equipment","name":"Commercial Steam Press","price":1599.99},
{"category":"Laundry Equipment","name":"Laundry Folding Table","price":449.99},
{"category":"Laundry Equipment","name":"Laundry Sorting Cart","price":299.99},
{"category":"Laundry Equipment","name":"Industrial Clothes Rack","price":249.99},
{"category":"Laundry Equipment","name":"Coin Operated Washer","price":3599.99},
{"category":"Laundry Equipment","name":"Coin Operated Dryer","price":3399.99},
{"category":"Laundry Equipment","name":"Laundry Detergent Dispenser","price":189.99},

# ==========================
# PETROL STATION EQUIPMENT
# ==========================

{"category":"Petrol Station Equipment","name":"Fuel Dispensing Pump","price":4899.99},
{"category":"Petrol Station Equipment","name":"Digital Fuel Flow Meter","price":699.99},
{"category":"Petrol Station Equipment","name":"Underground Fuel Tank Monitor","price":1999.99},
{"category":"Petrol Station Equipment","name":"Air Compressor for Tyres","price":899.99},
{"category":"Petrol Station Equipment","name":"Tyre Inflation Station","price":1199.99},
{"category":"Petrol Station Equipment","name":"Fuel Nozzle Set","price":149.99},
{"category":"Petrol Station Equipment","name":"Fuel Hose Reel","price":299.99},
{"category":"Petrol Station Equipment","name":"Oil Drain Tank","price":399.99},
{"category":"Petrol Station Equipment","name":"Vehicle Service Ramp","price":899.99},
{"category":"Petrol Station Equipment","name":"Wheel Balancing Machine","price":2499.99},

# ==========================
# WAREHOUSE EQUIPMENT
# ==========================

{"category":"Warehouse Equipment","name":"Electric Forklift","price":18999.99},
{"category":"Warehouse Equipment","name":"Reach Truck Forklift","price":22999.99},
{"category":"Warehouse Equipment","name":"Warehouse Rolling Ladder","price":699.99},
{"category":"Warehouse Equipment","name":"Heavy Duty Pallet Rack","price":899.99},
{"category":"Warehouse Equipment","name":"Warehouse Platform Trolley","price":299.99},
{"category":"Warehouse Equipment","name":"Barcode Inventory Scanner","price":349.99},
{"category":"Warehouse Equipment","name":"Industrial Shrink Wrapper","price":1599.99},
{"category":"Warehouse Equipment","name":"Warehouse Packing Table","price":649.99},
{"category":"Warehouse Equipment","name":"Hydraulic Lift Table","price":1299.99},
{"category":"Warehouse Equipment","name":"Warehouse Safety Barrier","price":249.99},

# ==========================
# TEXTILE EQUIPMENT
# ==========================

{"category":"Textile Equipment","name":"Industrial Sewing Machine","price":1499.99},
{"category":"Textile Equipment","name":"Embroidery Machine","price":3999.99},
{"category":"Textile Equipment","name":"Fabric Cutting Machine","price":1199.99},
{"category":"Textile Equipment","name":"Industrial Overlock Machine","price":999.99},
{"category":"Textile Equipment","name":"Button Attaching Machine","price":1499.99},
{"category":"Textile Equipment","name":"Fabric Inspection Machine","price":2899.99},
{"category":"Textile Equipment","name":"Automatic Thread Trimmer","price":699.99},
{"category":"Textile Equipment","name":"Steam Garment Finisher","price":899.99},
{"category":"Textile Equipment","name":"Industrial Fabric Roller","price":599.99},
{"category":"Textile Equipment","name":"Pattern Cutting Table","price":999.99},

]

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



