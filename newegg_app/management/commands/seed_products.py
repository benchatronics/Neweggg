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
# WELDING EQUIPMENT
# ==========================

{"category":"Welding Equipment","name":"MIG Welding Machine 250A","price":1499.99},
{"category":"Welding Equipment","name":"TIG Welding Machine 200A","price":1799.99},
{"category":"Welding Equipment","name":"Plasma Cutting Machine 60A","price":1899.99},
{"category":"Welding Equipment","name":"Welding Positioner Table","price":1299.99},
{"category":"Welding Equipment","name":"Auto Darkening Welding Helmet","price":169.99},
{"category":"Welding Equipment","name":"Heavy Duty Welding Cart","price":299.99},
{"category":"Welding Equipment","name":"Portable Welding Fume Extractor","price":999.99},
{"category":"Welding Equipment","name":"Magnetic Welding Clamp Set","price":89.99},
{"category":"Welding Equipment","name":"Welding Electrode Oven","price":649.99},
{"category":"Welding Equipment","name":"Industrial Spot Welder","price":2299.99},

# ==========================
# HVAC EQUIPMENT
# ==========================

{"category":"HVAC Equipment","name":"Portable Air Duct Blower","price":699.99},
{"category":"HVAC Equipment","name":"Digital Refrigerant Manifold Gauge","price":349.99},
{"category":"HVAC Equipment","name":"HVAC Vacuum Pump","price":499.99},
{"category":"HVAC Equipment","name":"Refrigerant Recovery Machine","price":1899.99},
{"category":"HVAC Equipment","name":"Coil Cleaning Machine","price":599.99},
{"category":"HVAC Equipment","name":"Duct Leakage Tester","price":1299.99},
{"category":"HVAC Equipment","name":"Portable Air Quality Meter","price":269.99},
{"category":"HVAC Equipment","name":"HVAC Pipe Bender Kit","price":159.99},
{"category":"HVAC Equipment","name":"Digital Clamp Thermometer","price":139.99},
{"category":"HVAC Equipment","name":"Condensate Pump","price":219.99},

# ==========================
# RETAIL EQUIPMENT
# ==========================

{"category":"Retail Equipment","name":"Retail Gondola Shelving","price":599.99},
{"category":"Retail Equipment","name":"Glass Display Showcase","price":899.99},
{"category":"Retail Equipment","name":"Checkout Counter","price":999.99},
{"category":"Retail Equipment","name":"Shopping Basket Set","price":149.99},
{"category":"Retail Equipment","name":"Retail Price Tag Gun","price":49.99},
{"category":"Retail Equipment","name":"Queue Barrier Stand","price":129.99},
{"category":"Retail Equipment","name":"Promotional Display Rack","price":249.99},
{"category":"Retail Equipment","name":"Retail Security Mirror","price":89.99},
{"category":"Retail Equipment","name":"Countertop Display Stand","price":79.99},
{"category":"Retail Equipment","name":"Merchandise Display Spinner","price":199.99},

# ==========================
# FISH FARMING EQUIPMENT
# ==========================

{"category":"Fish Farming Equipment","name":"Fish Pond Aerator","price":1199.99},
{"category":"Fish Farming Equipment","name":"Automatic Fish Feeder","price":399.99},
{"category":"Fish Farming Equipment","name":"Water Quality Test Kit","price":169.99},
{"category":"Fish Farming Equipment","name":"Fish Grading Basket","price":89.99},
{"category":"Fish Farming Equipment","name":"Pond Water Pump","price":799.99},
{"category":"Fish Farming Equipment","name":"Floating Fish Cage","price":2499.99},
{"category":"Fish Farming Equipment","name":"Aquaculture Oxygen Generator","price":3299.99},
{"category":"Fish Farming Equipment","name":"Fish Harvest Net","price":149.99},
{"category":"Fish Farming Equipment","name":"Pond Water Filter System","price":999.99},
{"category":"Fish Farming Equipment","name":"Digital Dissolved Oxygen Meter","price":459.99},

# ==========================
# POS EQUIPMENT
# ==========================

{"category":"POS Equipment","name":"15 Inch POS Touchscreen Terminal","price":999.99},
{"category":"POS Equipment","name":"Thermal Receipt Printer","price":189.99},
{"category":"POS Equipment","name":"USB Barcode Scanner","price":89.99},
{"category":"POS Equipment","name":"Cash Drawer Heavy Duty","price":169.99},
{"category":"POS Equipment","name":"Customer Pole Display","price":129.99},
{"category":"POS Equipment","name":"Wireless Barcode Scanner","price":149.99},
{"category":"POS Equipment","name":"POS Card Reader","price":249.99},
{"category":"POS Equipment","name":"Portable POS Terminal","price":699.99},
{"category":"POS Equipment","name":"Barcode Label Printer","price":299.99},
{"category":"POS Equipment","name":"POS Keyboard with Magnetic Reader","price":219.99},

# ==========================
# WOODWORKING EQUIPMENT
# ==========================

{"category":"Woodworking Equipment","name":"Cabinet Table Saw","price":2499.99},
{"category":"Woodworking Equipment","name":"Thickness Planer 13 Inch","price":899.99},
{"category":"Woodworking Equipment","name":"Wood Jointer Machine","price":1499.99},
{"category":"Woodworking Equipment","name":"Floor Standing Band Saw","price":1699.99},
{"category":"Woodworking Equipment","name":"Wood Lathe Machine","price":1299.99},
{"category":"Woodworking Equipment","name":"Drum Sanding Machine","price":1899.99},
{"category":"Woodworking Equipment","name":"Dust Collection System","price":999.99},
{"category":"Woodworking Equipment","name":"Router Table Station","price":649.99},
{"category":"Woodworking Equipment","name":"Edge Banding Machine","price":2999.99},
{"category":"Woodworking Equipment","name":"Wood Mortising Machine","price":1199.99},

# ==========================
# CONSTRUCTION EQUIPMENT
# ==========================

{"category":"Construction Equipment","name":"Concrete Power Trowel","price":2299.99},
{"category":"Construction Equipment","name":"Plate Compactor Machine","price":1499.99},
{"category":"Construction Equipment","name":"Concrete Vibrator","price":499.99},
{"category":"Construction Equipment","name":"Rebar Cutting Machine","price":1899.99},
{"category":"Construction Equipment","name":"Rebar Bending Machine","price":1999.99},
{"category":"Construction Equipment","name":"Portable Cement Mixer","price":999.99},
{"category":"Construction Equipment","name":"Laser Level System","price":449.99},
{"category":"Construction Equipment","name":"Scaffolding Frame Set","price":1299.99},
{"category":"Construction Equipment","name":"Brick Cutting Saw","price":1599.99},
{"category":"Construction Equipment","name":"Concrete Core Drill Machine","price":1699.99},

# ==========================
# BEEKEEPING EQUIPMENT
# ==========================

{"category":"Beekeeping Equipment","name":"Langstroth Beehive Kit","price":299.99},
{"category":"Beekeeping Equipment","name":"Electric Honey Extractor","price":899.99},
{"category":"Beekeeping Equipment","name":"Bee Smoker Stainless Steel","price":49.99},
{"category":"Beekeeping Equipment","name":"Protective Beekeeping Suit","price":139.99},
{"category":"Beekeeping Equipment","name":"Bee Hive Tool Set","price":39.99},
{"category":"Beekeeping Equipment","name":"Honey Uncapping Knife","price":59.99},
{"category":"Beekeeping Equipment","name":"Queen Bee Rearing Kit","price":149.99},
{"category":"Beekeeping Equipment","name":"Bee Feeder Box","price":34.99},
{"category":"Beekeeping Equipment","name":"Honey Storage Bucket","price":69.99},
{"category":"Beekeeping Equipment","name":"Bee Frame Holder","price":44.99},

# ==========================
# AUTO REPAIR EQUIPMENT
# ==========================

{"category":"Auto Repair Equipment","name":"2 Post Vehicle Lift","price":4999.99},
{"category":"Auto Repair Equipment","name":"Hydraulic Transmission Jack","price":699.99},
{"category":"Auto Repair Equipment","name":"Engine Hoist Crane","price":899.99},
{"category":"Auto Repair Equipment","name":"Engine Stand Heavy Duty","price":249.99},
{"category":"Auto Repair Equipment","name":"Brake Disc Lathe Machine","price":3599.99},
{"category":"Auto Repair Equipment","name":"Injector Cleaning Machine","price":1499.99},
{"category":"Auto Repair Equipment","name":"Battery Load Tester","price":199.99},
{"category":"Auto Repair Equipment","name":"Radiator Pressure Tester","price":169.99},
{"category":"Auto Repair Equipment","name":"Engine Compression Tester","price":149.99},
{"category":"Auto Repair Equipment","name":"Wheel Alignment System","price":8999.99},

# ==========================
# SOLAR EQUIPMENT
# ==========================

{"category":"Solar Equipment","name":"Monocrystalline Solar Panel 550W","price":329.99},
{"category":"Solar Equipment","name":"Portable Solar Generator","price":1499.99},
{"category":"Solar Equipment","name":"Hybrid Solar Inverter 10kW","price":2899.99},
{"category":"Solar Equipment","name":"Lithium Battery Cabinet","price":2399.99},
{"category":"Solar Equipment","name":"Solar Panel Mounting Rail Kit","price":229.99},
{"category":"Solar Equipment","name":"MC4 Connector Kit","price":39.99},
{"category":"Solar Equipment","name":"Solar Cable 100m Roll","price":179.99},
{"category":"Solar Equipment","name":"DC Circuit Breaker Box","price":149.99},
{"category":"Solar Equipment","name":"Solar Panel Cleaning Brush","price":119.99},
{"category":"Solar Equipment","name":"Portable Solar Power Station","price":999.99},

# ==========================
# WOODWORKING EQUIPMENT
# ==========================

{"category":"Woodworking Equipment","name":"Cabinet Table Saw","price":2499.99},
{"category":"Woodworking Equipment","name":"Thickness Planer 13 Inch","price":899.99},
{"category":"Woodworking Equipment","name":"Wood Jointer Machine","price":1499.99},
{"category":"Woodworking Equipment","name":"Floor Standing Band Saw","price":1699.99},
{"category":"Woodworking Equipment","name":"Wood Lathe Machine","price":1299.99},
{"category":"Woodworking Equipment","name":"Drum Sanding Machine","price":1899.99},
{"category":"Woodworking Equipment","name":"Dust Collection System","price":999.99},
{"category":"Woodworking Equipment","name":"Router Table Station","price":649.99},
{"category":"Woodworking Equipment","name":"Edge Banding Machine","price":2999.99},
{"category":"Woodworking Equipment","name":"Wood Mortising Machine","price":1199.99},

# ==========================
# CONSTRUCTION EQUIPMENT
# ==========================

{"category":"Construction Equipment","name":"Concrete Power Trowel","price":2299.99},
{"category":"Construction Equipment","name":"Plate Compactor Machine","price":1499.99},
{"category":"Construction Equipment","name":"Concrete Vibrator","price":499.99},
{"category":"Construction Equipment","name":"Rebar Cutting Machine","price":1899.99},
{"category":"Construction Equipment","name":"Rebar Bending Machine","price":1999.99},
{"category":"Construction Equipment","name":"Portable Cement Mixer","price":999.99},
{"category":"Construction Equipment","name":"Laser Level System","price":449.99},
{"category":"Construction Equipment","name":"Scaffolding Frame Set","price":1299.99},
{"category":"Construction Equipment","name":"Brick Cutting Saw","price":1599.99},
{"category":"Construction Equipment","name":"Concrete Core Drill Machine","price":1699.99},

# ==========================
# BEEKEEPING EQUIPMENT
# ==========================

{"category":"Beekeeping Equipment","name":"Langstroth Beehive Kit","price":299.99},
{"category":"Beekeeping Equipment","name":"Electric Honey Extractor","price":899.99},
{"category":"Beekeeping Equipment","name":"Bee Smoker Stainless Steel","price":49.99},
{"category":"Beekeeping Equipment","name":"Protective Beekeeping Suit","price":139.99},
{"category":"Beekeeping Equipment","name":"Bee Hive Tool Set","price":39.99},
{"category":"Beekeeping Equipment","name":"Honey Uncapping Knife","price":59.99},
{"category":"Beekeeping Equipment","name":"Queen Bee Rearing Kit","price":149.99},
{"category":"Beekeeping Equipment","name":"Bee Feeder Box","price":34.99},
{"category":"Beekeeping Equipment","name":"Honey Storage Bucket","price":69.99},
{"category":"Beekeeping Equipment","name":"Bee Frame Holder","price":44.99},

# ==========================
# AUTO REPAIR EQUIPMENT
# ==========================

{"category":"Auto Repair Equipment","name":"2 Post Vehicle Lift","price":4999.99},
{"category":"Auto Repair Equipment","name":"Hydraulic Transmission Jack","price":699.99},
{"category":"Auto Repair Equipment","name":"Engine Hoist Crane","price":899.99},
{"category":"Auto Repair Equipment","name":"Engine Stand Heavy Duty","price":249.99},
{"category":"Auto Repair Equipment","name":"Brake Disc Lathe Machine","price":3599.99},
{"category":"Auto Repair Equipment","name":"Injector Cleaning Machine","price":1499.99},
{"category":"Auto Repair Equipment","name":"Battery Load Tester","price":199.99},
{"category":"Auto Repair Equipment","name":"Radiator Pressure Tester","price":169.99},
{"category":"Auto Repair Equipment","name":"Engine Compression Tester","price":149.99},
{"category":"Auto Repair Equipment","name":"Wheel Alignment System","price":8999.99},

# ==========================
# SOLAR EQUIPMENT
# ==========================

{"category":"Solar Equipment","name":"Monocrystalline Solar Panel 550W","price":329.99},
{"category":"Solar Equipment","name":"Portable Solar Generator","price":1499.99},
{"category":"Solar Equipment","name":"Hybrid Solar Inverter 10kW","price":2899.99},
{"category":"Solar Equipment","name":"Lithium Battery Cabinet","price":2399.99},
{"category":"Solar Equipment","name":"Solar Panel Mounting Rail Kit","price":229.99},
{"category":"Solar Equipment","name":"MC4 Connector Kit","price":39.99},
{"category":"Solar Equipment","name":"Solar Cable 100m Roll","price":179.99},
{"category":"Solar Equipment","name":"DC Circuit Breaker Box","price":149.99},
{"category":"Solar Equipment","name":"Solar Panel Cleaning Brush","price":119.99},
{"category":"Solar Equipment","name":"Portable Solar Power Station","price":999.99},


# ==========================
# CNC EQUIPMENT
# ==========================

{"category":"CNC Equipment","name":"CNC Router Machine 1325","price":8999.99},
{"category":"CNC Equipment","name":"Desktop CNC Milling Machine","price":4599.99},
{"category":"CNC Equipment","name":"CNC Plasma Cutting Table","price":7499.99},
{"category":"CNC Equipment","name":"CNC Wood Engraving Machine","price":3999.99},
{"category":"CNC Equipment","name":"CNC Lathe Machine","price":12499.99},
{"category":"CNC Equipment","name":"Automatic Tool Changer Spindle","price":1699.99},
{"category":"CNC Equipment","name":"CNC Rotary Axis Attachment","price":999.99},
{"category":"CNC Equipment","name":"CNC Vacuum Hold Down Table","price":2499.99},
{"category":"CNC Equipment","name":"Industrial CNC Controller","price":1399.99},
{"category":"CNC Equipment","name":"CNC Machine Coolant System","price":699.99},

# ==========================
# GLASS & ALUMINUM EQUIPMENT
# ==========================

{"category":"Glass & Aluminum Equipment","name":"Glass Edge Polishing Machine","price":6999.99},
{"category":"Glass & Aluminum Equipment","name":"Automatic Glass Cutter","price":4899.99},
{"category":"Glass & Aluminum Equipment","name":"Glass Lifting Suction Device","price":699.99},
{"category":"Glass & Aluminum Equipment","name":"Aluminum Profile Cutting Saw","price":2499.99},
{"category":"Glass & Aluminum Equipment","name":"Corner Crimping Machine","price":3599.99},
{"category":"Glass & Aluminum Equipment","name":"Glass Sandblasting Cabinet","price":4299.99},
{"category":"Glass & Aluminum Equipment","name":"Aluminum Punching Machine","price":2899.99},
{"category":"Glass & Aluminum Equipment","name":"Glass Washing Machine","price":8999.99},
{"category":"Glass & Aluminum Equipment","name":"Insulated Glass Production Table","price":6999.99},
{"category":"Glass & Aluminum Equipment","name":"Portable Glass Vacuum Lifter","price":1199.99},

# ==========================
# WASTE MANAGEMENT EQUIPMENT
# ==========================

{"category":"Waste Management Equipment","name":"Industrial Waste Compactor","price":9999.99},
{"category":"Waste Management Equipment","name":"Hydraulic Cardboard Baler","price":7499.99},
{"category":"Waste Management Equipment","name":"Plastic Bottle Crusher","price":3299.99},
{"category":"Waste Management Equipment","name":"Organic Waste Shredder","price":2999.99},
{"category":"Waste Management Equipment","name":"Industrial Garbage Bin 1100L","price":399.99},
{"category":"Waste Management Equipment","name":"Commercial Recycling Station","price":599.99},
{"category":"Waste Management Equipment","name":"Waste Bin Tipping Lift","price":2499.99},
{"category":"Waste Management Equipment","name":"Drum Crusher Machine","price":5499.99},
{"category":"Waste Management Equipment","name":"Industrial Can Compactor","price":2199.99},
{"category":"Waste Management Equipment","name":"Waste Sorting Conveyor","price":15999.99},

# ==========================
# BROADCASTING EQUIPMENT
# ==========================

{"category":"Broadcasting Equipment","name":"4K Studio Video Switcher","price":2999.99},
{"category":"Broadcasting Equipment","name":"Broadcast Camera Control Unit","price":4899.99},
{"category":"Broadcasting Equipment","name":"Studio Teleprompter","price":1299.99},
{"category":"Broadcasting Equipment","name":"Broadcast Audio Mixer","price":1999.99},
{"category":"Broadcasting Equipment","name":"Rack Mount Video Encoder","price":1599.99},
{"category":"Broadcasting Equipment","name":"Professional Studio Monitor Speaker","price":899.99},
{"category":"Broadcasting Equipment","name":"Wireless IFB Communication System","price":1399.99},
{"category":"Broadcasting Equipment","name":"Broadcast Equipment Rack Cabinet","price":799.99},
{"category":"Broadcasting Equipment","name":"Studio Boom Microphone Stand","price":189.99},
{"category":"Broadcasting Equipment","name":"Broadcast Waveform Monitor","price":3499.99},

# ==========================
# 3D PRINTING EQUIPMENT
# ==========================

{"category":"3D Printing Equipment","name":"Industrial FDM 3D Printer","price":5499.99},
{"category":"3D Printing Equipment","name":"Large Format Resin 3D Printer","price":3999.99},
{"category":"3D Printing Equipment","name":"3D Printer Filament Dryer","price":199.99},
{"category":"3D Printing Equipment","name":"Automatic Filament Spool Holder","price":89.99},
{"category":"3D Printing Equipment","name":"3D Printer Enclosure Cabinet","price":349.99},
{"category":"3D Printing Equipment","name":"Resin Washing Station","price":299.99},
{"category":"3D Printing Equipment","name":"UV Resin Curing Chamber","price":269.99},
{"category":"3D Printing Equipment","name":"Industrial PLA Filament 5kg","price":139.99},
{"category":"3D Printing Equipment","name":"High Speed 3D Printer Nozzle Kit","price":69.99},
{"category":"3D Printing Equipment","name":"3D Printer Build Plate","price":119.99},


# ==========================
# VETERINARY EQUIPMENT
# ==========================

{"category":"Veterinary Equipment","name":"Veterinary Examination Table","price":1499.99},
{"category":"Veterinary Equipment","name":"Animal Operating Table","price":3299.99},
{"category":"Veterinary Equipment","name":"Veterinary Ultrasound Scanner","price":7999.99},
{"category":"Veterinary Equipment","name":"Animal Infusion Pump","price":899.99},
{"category":"Veterinary Equipment","name":"Veterinary Oxygen Concentrator","price":1599.99},
{"category":"Veterinary Equipment","name":"Animal Cage Stainless Steel","price":799.99},
{"category":"Veterinary Equipment","name":"Veterinary Surgical Light","price":1899.99},
{"category":"Veterinary Equipment","name":"Pet Recovery Cage","price":699.99},
{"category":"Veterinary Equipment","name":"Animal Dental Unit","price":6499.99},
{"category":"Veterinary Equipment","name":"Portable Veterinary Monitor","price":2299.99},

# ==========================
# OPTICAL EQUIPMENT
# ==========================

{"category":"Optical Equipment","name":"Auto Lens Edging Machine","price":7499.99},
{"category":"Optical Equipment","name":"Digital Lensmeter","price":2299.99},
{"category":"Optical Equipment","name":"Auto Refractometer","price":4899.99},
{"category":"Optical Equipment","name":"Optical Frame Heater","price":299.99},
{"category":"Optical Equipment","name":"Pupil Distance Meter","price":699.99},
{"category":"Optical Equipment","name":"Trial Lens Set","price":899.99},
{"category":"Optical Equipment","name":"Optometry Examination Chair","price":2999.99},
{"category":"Optical Equipment","name":"Visual Acuity Chart LED","price":249.99},
{"category":"Optical Equipment","name":"Slit Lamp Microscope","price":5999.99},
{"category":"Optical Equipment","name":"Lens Ultrasonic Cleaner","price":399.99},

# ==========================
# TATTOO EQUIPMENT
# ==========================

{"category":"Tattoo Equipment","name":"Professional Tattoo Machine Kit","price":499.99},
{"category":"Tattoo Equipment","name":"Wireless Tattoo Pen","price":399.99},
{"category":"Tattoo Equipment","name":"Tattoo Power Supply","price":169.99},
{"category":"Tattoo Equipment","name":"Adjustable Tattoo Chair","price":999.99},
{"category":"Tattoo Equipment","name":"Tattoo Workstation Cabinet","price":799.99},
{"category":"Tattoo Equipment","name":"LED Tattoo Examination Lamp","price":229.99},
{"category":"Tattoo Equipment","name":"Tattoo Ink Storage Rack","price":119.99},
{"category":"Tattoo Equipment","name":"Portable Tattoo Arm Rest","price":159.99},
{"category":"Tattoo Equipment","name":"Professional Tattoo Foot Pedal","price":59.99},
{"category":"Tattoo Equipment","name":"Tattoo Needle Cartridge Organizer","price":89.99},

# ==========================
# SPA EQUIPMENT
# ==========================

{"category":"Spa Equipment","name":"Luxury Spa Massage Bed","price":1599.99},
{"category":"Spa Equipment","name":"Hot Stone Massage Warmer","price":249.99},
{"category":"Spa Equipment","name":"Facial Steamer Professional","price":699.99},
{"category":"Spa Equipment","name":"Hydro Facial Machine","price":4299.99},
{"category":"Spa Equipment","name":"Spa Towel Warmer Cabinet","price":399.99},
{"category":"Spa Equipment","name":"Portable Massage Table Deluxe","price":499.99},
{"category":"Spa Equipment","name":"Aromatherapy Diffuser Tower","price":199.99},
{"category":"Spa Equipment","name":"Foot Spa Therapy Chair","price":1899.99},
{"category":"Spa Equipment","name":"Professional Wax Heater","price":129.99},
{"category":"Spa Equipment","name":"LED Facial Therapy Mask","price":349.99},

# ==========================
# METALWORKING EQUIPMENT
# ==========================

{"category":"Metalworking Equipment","name":"Hydraulic Metal Shearing Machine","price":9499.99},
{"category":"Metalworking Equipment","name":"Metal Band Saw Machine","price":2899.99},
{"category":"Metalworking Equipment","name":"Sheet Metal Rolling Machine","price":4999.99},
{"category":"Metalworking Equipment","name":"Hydraulic Press Brake","price":14999.99},
{"category":"Metalworking Equipment","name":"Magnetic Drill Press","price":799.99},
{"category":"Metalworking Equipment","name":"Industrial Bench Grinder","price":599.99},
{"category":"Metalworking Equipment","name":"Pipe Threading Machine","price":1999.99},
{"category":"Metalworking Equipment","name":"Metal Surface Grinding Machine","price":6999.99},
{"category":"Metalworking Equipment","name":"Horizontal Metal Cutting Saw","price":2499.99},
{"category":"Metalworking Equipment","name":"Industrial Tube Bending Machine","price":5999.99},



# ==========================
# DRONE EQUIPMENT
# ==========================

{"category":"Drone Equipment","name":"Professional Survey Drone","price":8999.99},
{"category":"Drone Equipment","name":"Agricultural Spraying Drone","price":15999.99},
{"category":"Drone Equipment","name":"Thermal Imaging Drone","price":12999.99},
{"category":"Drone Equipment","name":"Drone Landing Pad","price":89.99},
{"category":"Drone Equipment","name":"Drone Battery Charging Hub","price":299.99},
{"category":"Drone Equipment","name":"Drone Remote Controller","price":799.99},
{"category":"Drone Equipment","name":"Drone Propeller Set","price":59.99},
{"category":"Drone Equipment","name":"Drone Carrying Backpack","price":189.99},
{"category":"Drone Equipment","name":"Drone Battery Pack","price":249.99},
{"category":"Drone Equipment","name":"Drone Signal Range Extender","price":149.99},

# ==========================
# TELESCOPE EQUIPMENT
# ==========================

{"category":"Telescope Equipment","name":"Computerized Reflector Telescope","price":2499.99},
{"category":"Telescope Equipment","name":"Refractor Astronomy Telescope","price":1299.99},
{"category":"Telescope Equipment","name":"Dobsonian Telescope 10 Inch","price":1899.99},
{"category":"Telescope Equipment","name":"Motorized Equatorial Mount","price":1699.99},
{"category":"Telescope Equipment","name":"Astronomy Eyepiece Kit","price":349.99},
{"category":"Telescope Equipment","name":"Telescope Finder Scope","price":149.99},
{"category":"Telescope Equipment","name":"Portable Telescope Tripod","price":299.99},
{"category":"Telescope Equipment","name":"Solar Telescope Filter","price":129.99},
{"category":"Telescope Equipment","name":"CCD Astronomy Camera","price":999.99},
{"category":"Telescope Equipment","name":"Astronomical Star Tracker","price":799.99},

# ==========================
# ELECTRICAL SUPPLIES
# ==========================

{"category":"Electrical Supplies","name":"Automatic Transfer Switch 100A","price":699.99},
{"category":"Electrical Supplies","name":"Distribution Board 24 Way","price":249.99},
{"category":"Electrical Supplies","name":"Industrial Circuit Breaker","price":119.99},
{"category":"Electrical Supplies","name":"Copper Cable Lug Kit","price":69.99},
{"category":"Electrical Supplies","name":"Cable Tray System","price":499.99},
{"category":"Electrical Supplies","name":"Electrical Insulation Tester","price":399.99},
{"category":"Electrical Supplies","name":"Industrial Extension Cable Reel","price":179.99},
{"category":"Electrical Supplies","name":"Digital Phase Sequence Tester","price":159.99},
{"category":"Electrical Supplies","name":"Electrical Junction Box","price":49.99},
{"category":"Electrical Supplies","name":"Industrial Power Socket Panel","price":229.99},

# ==========================
# PLUMBING SUPPLIES
# ==========================

{"category":"Plumbing Supplies","name":"PEX Pipe Expansion Tool","price":499.99},
{"category":"Plumbing Supplies","name":"Electric Pipe Threading Machine","price":2499.99},
{"category":"Plumbing Supplies","name":"Drain Cleaning Machine","price":1199.99},
{"category":"Plumbing Supplies","name":"Hydro Jet Drain Cleaner","price":3999.99},
{"category":"Plumbing Supplies","name":"Pipe Leak Detection Kit","price":799.99},
{"category":"Plumbing Supplies","name":"Copper Pipe Cutter","price":89.99},
{"category":"Plumbing Supplies","name":"Pipe Freezing Kit","price":649.99},
{"category":"Plumbing Supplies","name":"Plumbing Inspection Camera","price":1499.99},
{"category":"Plumbing Supplies","name":"PVC Pipe Welding Machine","price":699.99},
{"category":"Plumbing Supplies","name":"Water Pressure Test Pump","price":329.99},

# ==========================
# CASH HANDLING EQUIPMENT
# ==========================

{"category":"Cash Handling Equipment","name":"Mixed Bill Money Counter","price":999.99},
{"category":"Cash Handling Equipment","name":"Coin Counting Machine","price":699.99},
{"category":"Cash Handling Equipment","name":"Counterfeit Money Detector","price":199.99},
{"category":"Cash Handling Equipment","name":"Cash Deposit Drawer","price":349.99},
{"category":"Cash Handling Equipment","name":"Cash Handling Trolley","price":899.99},
{"category":"Cash Handling Equipment","name":"Currency Bundling Machine","price":1599.99},
{"category":"Cash Handling Equipment","name":"Cash Deposit Safe Box","price":1499.99},
{"category":"Cash Handling Equipment","name":"Electronic Cash Register","price":699.99},
{"category":"Cash Handling Equipment","name":"Bank Coin Wrapper Machine","price":549.99},
{"category":"Cash Handling Equipment","name":"Currency Vacuum Packing Machine","price":1199.99},


# ==========================
# EVENT EQUIPMENT
# ==========================

{"category":"Event Equipment","name":"Portable Stage Platform","price":2499.99},
{"category":"Event Equipment","name":"Aluminum Stage Truss System","price":3999.99},
{"category":"Event Equipment","name":"Professional Podium Lectern","price":699.99},
{"category":"Event Equipment","name":"Foldable Banquet Table","price":229.99},
{"category":"Event Equipment","name":"Premium Banquet Chair","price":89.99},
{"category":"Event Equipment","name":"VIP Crowd Control Barrier","price":159.99},
{"category":"Event Equipment","name":"Outdoor Event Canopy Tent","price":1299.99},
{"category":"Event Equipment","name":"Portable Ticket Booth","price":1899.99},
{"category":"Event Equipment","name":"Stage Safety Barrier","price":349.99},
{"category":"Event Equipment","name":"Event Registration Counter","price":899.99},

# ==========================
# STAGE LIGHTING EQUIPMENT
# ==========================

{"category":"Stage Lighting Equipment","name":"Moving Head Beam Light","price":799.99},
{"category":"Stage Lighting Equipment","name":"LED PAR Stage Light","price":179.99},
{"category":"Stage Lighting Equipment","name":"DMX Lighting Controller","price":649.99},
{"category":"Stage Lighting Equipment","name":"Laser Stage Light Projector","price":499.99},
{"category":"Stage Lighting Equipment","name":"Professional Follow Spot Light","price":1599.99},
{"category":"Stage Lighting Equipment","name":"LED Blinder Light","price":349.99},
{"category":"Stage Lighting Equipment","name":"Stage Fog Machine","price":269.99},
{"category":"Stage Lighting Equipment","name":"Bubble Effect Machine","price":229.99},
{"category":"Stage Lighting Equipment","name":"Snow Effect Machine","price":499.99},
{"category":"Stage Lighting Equipment","name":"DMX Signal Splitter","price":149.99},

# ==========================
# AUDIO EQUIPMENT
# ==========================

{"category":"Audio Equipment","name":"Digital Audio Mixer 32 Channel","price":3499.99},
{"category":"Audio Equipment","name":"Professional Line Array Speaker","price":2299.99},
{"category":"Audio Equipment","name":"Powered Subwoofer 18 Inch","price":1399.99},
{"category":"Audio Equipment","name":"Wireless Handheld Microphone System","price":699.99},
{"category":"Audio Equipment","name":"Digital Audio Processor","price":999.99},
{"category":"Audio Equipment","name":"Rack Mount Power Amplifier","price":1299.99},
{"category":"Audio Equipment","name":"Portable PA Speaker System","price":999.99},
{"category":"Audio Equipment","name":"Audio Snake Cable 32 Channel","price":449.99},
{"category":"Audio Equipment","name":"Professional Stage Monitor Speaker","price":699.99},
{"category":"Audio Equipment","name":"Wireless In Ear Monitoring System","price":899.99},

# ==========================
# SUPERMARKET EQUIPMENT
# ==========================

{"category":"Supermarket Equipment","name":"Supermarket Checkout Conveyor","price":3499.99},
{"category":"Supermarket Equipment","name":"Shopping Cart 100L","price":199.99},
{"category":"Supermarket Equipment","name":"Produce Display Rack","price":799.99},
{"category":"Supermarket Equipment","name":"Open Display Chiller","price":4999.99},
{"category":"Supermarket Equipment","name":"Shopping Basket Trolley","price":169.99},
{"category":"Supermarket Equipment","name":"Electronic Price Display","price":79.99},
{"category":"Supermarket Equipment","name":"Vegetable Display Stand","price":699.99},
{"category":"Supermarket Equipment","name":"Bakery Display Shelf","price":899.99},
{"category":"Supermarket Equipment","name":"Impulse Checkout Rack","price":299.99},
{"category":"Supermarket Equipment","name":"Shopping Cart Organizer","price":399.99},

# ==========================
# BUTCHERY EQUIPMENT
# ==========================

{"category":"Butchery Equipment","name":"Commercial Bone Saw Machine","price":2699.99},
{"category":"Butchery Equipment","name":"Stainless Steel Butcher Table","price":899.99},
{"category":"Butchery Equipment","name":"Meat Band Saw","price":3299.99},
{"category":"Butchery Equipment","name":"Commercial Meat Tenderizer","price":1499.99},
{"category":"Butchery Equipment","name":"Sausage Filling Machine","price":699.99},
{"category":"Butchery Equipment","name":"Meat Vacuum Tumbler","price":2899.99},
{"category":"Butchery Equipment","name":"Commercial Meat Slicer","price":999.99},
{"category":"Butchery Equipment","name":"Meat Hanging Rail System","price":799.99},
{"category":"Butchery Equipment","name":"Stainless Steel Meat Hook Set","price":129.99},
{"category":"Butchery Equipment","name":"Commercial Meat Mincer","price":1599.99},


# ==========================
# ICE CREAM SHOP EQUIPMENT
# ==========================

{"category":"Ice Cream Shop Equipment","name":"Soft Serve Ice Cream Machine","price":4299.99},
{"category":"Ice Cream Shop Equipment","name":"Gelato Display Freezer","price":5999.99},
{"category":"Ice Cream Shop Equipment","name":"Ice Cream Cone Dispenser","price":79.99},
{"category":"Ice Cream Shop Equipment","name":"Milkshake Blender Station","price":899.99},
{"category":"Ice Cream Shop Equipment","name":"Commercial Waffle Cone Maker","price":1299.99},
{"category":"Ice Cream Shop Equipment","name":"Ice Cream Topping Station","price":999.99},
{"category":"Ice Cream Shop Equipment","name":"Ice Cream Dipping Cabinet","price":3499.99},
{"category":"Ice Cream Shop Equipment","name":"Frozen Yogurt Machine","price":3899.99},
{"category":"Ice Cream Shop Equipment","name":"Ice Cream Scoop Warmer","price":149.99},
{"category":"Ice Cream Shop Equipment","name":"Commercial Blast Freezer","price":4999.99},

# ==========================
# JUICE BAR EQUIPMENT
# ==========================

{"category":"Juice Bar Equipment","name":"Commercial Cold Press Juicer","price":2499.99},
{"category":"Juice Bar Equipment","name":"High Speed Blender","price":799.99},
{"category":"Juice Bar Equipment","name":"Automatic Citrus Juicer","price":1499.99},
{"category":"Juice Bar Equipment","name":"Fruit Display Refrigerator","price":2899.99},
{"category":"Juice Bar Equipment","name":"Commercial Ice Crusher","price":699.99},
{"category":"Juice Bar Equipment","name":"Smoothie Preparation Station","price":1899.99},
{"category":"Juice Bar Equipment","name":"Stainless Steel Juice Dispenser","price":499.99},
{"category":"Juice Bar Equipment","name":"Fresh Fruit Cutting Table","price":799.99},
{"category":"Juice Bar Equipment","name":"Commercial Blender Sound Enclosure","price":299.99},
{"category":"Juice Bar Equipment","name":"Beverage Cup Sealing Machine","price":899.99},

# ==========================
# OFFICE RECEPTION EQUIPMENT
# ==========================

{"category":"Office Reception Equipment","name":"Digital Visitor Check-In Kiosk","price":2499.99},
{"category":"Office Reception Equipment","name":"Reception Queue Management System","price":3299.99},
{"category":"Office Reception Equipment","name":"Visitor Badge Printer","price":999.99},
{"category":"Office Reception Equipment","name":"Reception Brochure Display Stand","price":199.99},
{"category":"Office Reception Equipment","name":"Digital Welcome Display Screen","price":1499.99},
{"category":"Office Reception Equipment","name":"Reception Counter Bell","price":29.99},
{"category":"Office Reception Equipment","name":"Visitor Sign-In Tablet","price":499.99},
{"category":"Office Reception Equipment","name":"Reception Literature Rack","price":249.99},
{"category":"Office Reception Equipment","name":"Reception Name Plate Holder","price":24.99},
{"category":"Office Reception Equipment","name":"Digital Appointment Display Board","price":1299.99},

# ==========================
# RECYCLING EQUIPMENT
# ==========================

{"category":"Recycling Equipment","name":"Plastic Recycling Granulator","price":11999.99},
{"category":"Recycling Equipment","name":"Industrial Paper Shredder","price":4999.99},
{"category":"Recycling Equipment","name":"Plastic Washing Line","price":18999.99},
{"category":"Recycling Equipment","name":"Plastic Pelletizing Machine","price":24999.99},
{"category":"Recycling Equipment","name":"Glass Bottle Crusher","price":6999.99},
{"category":"Recycling Equipment","name":"Metal Scrap Baler","price":14999.99},
{"category":"Recycling Equipment","name":"Aluminum Can Crusher","price":3299.99},
{"category":"Recycling Equipment","name":"Industrial Conveyor Separator","price":8499.99},
{"category":"Recycling Equipment","name":"Magnetic Scrap Separator","price":4599.99},
{"category":"Recycling Equipment","name":"Recycling Sorting Table","price":1699.99},

# ==========================
# GOLF EQUIPMENT
# ==========================

{"category":"Golf Equipment","name":"Complete Golf Club Set","price":1499.99},
{"category":"Golf Equipment","name":"Golf Stand Bag","price":249.99},
{"category":"Golf Equipment","name":"Electric Golf Push Cart","price":999.99},
{"category":"Golf Equipment","name":"Laser Golf Rangefinder","price":399.99},
{"category":"Golf Equipment","name":"Golf Practice Net","price":199.99},
{"category":"Golf Equipment","name":"Portable Golf Hitting Mat","price":159.99},
{"category":"Golf Equipment","name":"Golf Ball Collection Basket","price":89.99},
{"category":"Golf Equipment","name":"Golf Swing Trainer","price":149.99},
{"category":"Golf Equipment","name":"Golf Club Travel Case","price":229.99},
{"category":"Golf Equipment","name":"Automatic Golf Ball Dispenser","price":1899.99},

# ==========================
# ARCHERY EQUIPMENT
# ==========================

{"category":"Archery Equipment","name":"Recurve Bow Kit","price":399.99},
{"category":"Archery Equipment","name":"Compound Hunting Bow","price":899.99},
{"category":"Archery Equipment","name":"Carbon Arrow Set 12 Pack","price":149.99},
{"category":"Archery Equipment","name":"Archery Target Stand","price":229.99},
{"category":"Archery Equipment","name":"Foam Archery Target Block","price":189.99},
{"category":"Archery Equipment","name":"Bow Sight with Fiber Optics","price":119.99},
{"category":"Archery Equipment","name":"Bow Release Aid","price":79.99},
{"category":"Archery Equipment","name":"Archery Arm Guard","price":29.99},
{"category":"Archery Equipment","name":"Arrow Quiver","price":59.99},
{"category":"Archery Equipment","name":"Bow String Wax Kit","price":19.99},

# ==========================
# BILLIARDS EQUIPMENT
# ==========================

{"category":"Billiards Equipment","name":"Professional Pool Table 8ft","price":2499.99},
{"category":"Billiards Equipment","name":"Pool Cue Stick Premium","price":169.99},
{"category":"Billiards Equipment","name":"Billiard Ball Set","price":129.99},
{"category":"Billiards Equipment","name":"Wall Mounted Cue Rack","price":99.99},
{"category":"Billiards Equipment","name":"Pool Table Cover","price":89.99},
{"category":"Billiards Equipment","name":"Pool Cue Case","price":79.99},
{"category":"Billiards Equipment","name":"Cue Tip Repair Kit","price":39.99},
{"category":"Billiards Equipment","name":"Pool Table Brush","price":24.99},
{"category":"Billiards Equipment","name":"Cue Chalk Set","price":14.99},
{"category":"Billiards Equipment","name":"Bridge Cue Stick","price":69.99},

# ==========================
# DIVING EQUIPMENT
# ==========================

{"category":"Diving Equipment","name":"Scuba Diving Tank 12L","price":499.99},
{"category":"Diving Equipment","name":"Scuba Regulator Set","price":699.99},
{"category":"Diving Equipment","name":"Buoyancy Control Device","price":549.99},
{"category":"Diving Equipment","name":"Dive Computer Watch","price":899.99},
{"category":"Diving Equipment","name":"Full Face Diving Mask","price":199.99},
{"category":"Diving Equipment","name":"Open Heel Dive Fins","price":149.99},
{"category":"Diving Equipment","name":"Wetsuit 5mm Adult","price":249.99},
{"category":"Diving Equipment","name":"Underwater Dive Torch","price":129.99},
{"category":"Diving Equipment","name":"Surface Marker Buoy","price":59.99},
{"category":"Diving Equipment","name":"Mesh Diving Gear Bag","price":79.99},

# ==========================
# BAKERY ACCESSORIES
# ==========================

{"category":"Bakery Accessories","name":"Cake Decorating Turntable","price":69.99},
{"category":"Bakery Accessories","name":"Silicone Baking Mat Set","price":39.99},
{"category":"Bakery Accessories","name":"Pastry Piping Kit","price":49.99},
{"category":"Bakery Accessories","name":"Commercial Bread Proofing Basket","price":59.99},
{"category":"Bakery Accessories","name":"Cake Display Dome","price":89.99},
{"category":"Bakery Accessories","name":"Baking Cooling Rack","price":34.99},
{"category":"Bakery Accessories","name":"Adjustable Cake Leveler","price":29.99},
{"category":"Bakery Accessories","name":"Rolling Dough Pin","price":24.99},
{"category":"Bakery Accessories","name":"Pastry Scraper Set","price":19.99},
{"category":"Bakery Accessories","name":"Cookie Cutter Collection","price":39.99},

# ==========================
# CLEANING EQUIPMENT
# ==========================

{"category":"Cleaning Equipment","name":"Ride On Floor Scrubber","price":8499.99},
{"category":"Cleaning Equipment","name":"Industrial Wet Dry Vacuum","price":1299.99},
{"category":"Cleaning Equipment","name":"High Pressure Steam Cleaner","price":1899.99},
{"category":"Cleaning Equipment","name":"Automatic Floor Sweeper","price":5499.99},
{"category":"Cleaning Equipment","name":"Commercial Carpet Extractor","price":2499.99},
{"category":"Cleaning Equipment","name":"Battery Powered Floor Polisher","price":1699.99},
{"category":"Cleaning Equipment","name":"Window Cleaning Pole System","price":399.99},
{"category":"Cleaning Equipment","name":"Janitorial Cleaning Cart","price":499.99},
{"category":"Cleaning Equipment","name":"Industrial Mop Wringer Bucket","price":129.99},
{"category":"Cleaning Equipment","name":"Touchless Hand Sanitizer Dispenser","price":99.99},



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



