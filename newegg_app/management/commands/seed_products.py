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
# WATER TREATMENT EQUIPMENT
# ==========================

{"category":"Water Treatment Equipment","name":"Reverse Osmosis Water Purifier 1000LPH","price":7499.99},
{"category":"Water Treatment Equipment","name":"Industrial Water Softener System","price":4899.99},
{"category":"Water Treatment Equipment","name":"UV Water Sterilizer Unit","price":899.99},
{"category":"Water Treatment Equipment","name":"Multi Media Sand Filter","price":2299.99},
{"category":"Water Treatment Equipment","name":"Activated Carbon Water Filter","price":1699.99},
{"category":"Water Treatment Equipment","name":"Water Treatment Dosing Pump","price":599.99},
{"category":"Water Treatment Equipment","name":"Industrial Water Storage Tank","price":2599.99},
{"category":"Water Treatment Equipment","name":"Digital Water Quality Analyzer","price":1499.99},
{"category":"Water Treatment Equipment","name":"Automatic Chlorine Dosing System","price":1899.99},
{"category":"Water Treatment Equipment","name":"Commercial Water Filter Housing","price":399.99},

# ==========================
# HYDROPONIC EQUIPMENT
# ==========================

{"category":"Hydroponic Equipment","name":"NFT Hydroponic Growing System","price":1399.99},
{"category":"Hydroponic Equipment","name":"Deep Water Culture Kit","price":899.99},
{"category":"Hydroponic Equipment","name":"Hydroponic Grow Tent","price":699.99},
{"category":"Hydroponic Equipment","name":"LED Plant Grow Light 600W","price":499.99},
{"category":"Hydroponic Equipment","name":"Hydroponic Nutrient Mixing Tank","price":349.99},
{"category":"Hydroponic Equipment","name":"Digital EC Meter","price":89.99},
{"category":"Hydroponic Equipment","name":"Hydroponic Water Pump","price":149.99},
{"category":"Hydroponic Equipment","name":"Plant Net Pot Set","price":39.99},
{"category":"Hydroponic Equipment","name":"Rockwool Growing Cubes","price":59.99},
{"category":"Hydroponic Equipment","name":"Hydroponic Air Pump Kit","price":129.99},

# ==========================
# CAR WASH EQUIPMENT
# ==========================

{"category":"Car Wash Equipment","name":"Automatic Car Wash System","price":24999.99},
{"category":"Car Wash Equipment","name":"Commercial Foam Cannon","price":499.99},
{"category":"Car Wash Equipment","name":"Industrial Pressure Washer","price":1999.99},
{"category":"Car Wash Equipment","name":"Car Wash Vacuum Station","price":3999.99},
{"category":"Car Wash Equipment","name":"Vehicle Drying Blower","price":2999.99},
{"category":"Car Wash Equipment","name":"Foam Soap Dispensing System","price":699.99},
{"category":"Car Wash Equipment","name":"Wheel Cleaning Machine","price":2899.99},
{"category":"Car Wash Equipment","name":"Undercarriage Washer","price":899.99},
{"category":"Car Wash Equipment","name":"Water Recycling System","price":6499.99},
{"category":"Car Wash Equipment","name":"Commercial Vacuum Cleaner","price":799.99},

# ==========================
# PLAYGROUND EQUIPMENT
# ==========================

{"category":"Playground Equipment","name":"Outdoor Playground Slide","price":2499.99},
{"category":"Playground Equipment","name":"Children Swing Set","price":1799.99},
{"category":"Playground Equipment","name":"Climbing Dome Structure","price":3299.99},
{"category":"Playground Equipment","name":"Seesaw for Kids","price":699.99},
{"category":"Playground Equipment","name":"Playground Merry-Go-Round","price":1899.99},
{"category":"Playground Equipment","name":"Outdoor Monkey Bars","price":1599.99},
{"category":"Playground Equipment","name":"Spring Rider Animal","price":499.99},
{"category":"Playground Equipment","name":"Playground Safety Rubber Tiles","price":899.99},
{"category":"Playground Equipment","name":"Kids Climbing Wall Panel","price":999.99},
{"category":"Playground Equipment","name":"Outdoor Playhouse","price":2299.99},

# ==========================
# EV CHARGING EQUIPMENT
# ==========================

{"category":"EV Charging Equipment","name":"Level 2 EV Charging Station","price":1199.99},
{"category":"EV Charging Equipment","name":"DC Fast EV Charger 60kW","price":18999.99},
{"category":"EV Charging Equipment","name":"Portable EV Charger","price":499.99},
{"category":"EV Charging Equipment","name":"EV Charging Cable Type 2","price":299.99},
{"category":"EV Charging Equipment","name":"Wall Mounted EV Charger","price":999.99},
{"category":"EV Charging Equipment","name":"EV Charging Pedestal","price":699.99},
{"category":"EV Charging Equipment","name":"RFID EV Charging Controller","price":499.99},
{"category":"EV Charging Equipment","name":"Smart EV Energy Meter","price":399.99},
{"category":"EV Charging Equipment","name":"Dual Port EV Charging Station","price":3499.99},
{"category":"EV Charging Equipment","name":"EV Cable Management Holder","price":79.99},


# ==========================
# SURVEY EQUIPMENT
# ==========================

{"category":"Survey Equipment","name":"Robotic Total Station","price":18999.99},
{"category":"Survey Equipment","name":"Automatic Optical Level","price":1299.99},
{"category":"Survey Equipment","name":"GNSS RTK Survey Receiver","price":9999.99},
{"category":"Survey Equipment","name":"Survey Prism Kit","price":499.99},
{"category":"Survey Equipment","name":"Survey Tripod Heavy Duty","price":249.99},
{"category":"Survey Equipment","name":"Measuring Wheel Digital","price":149.99},
{"category":"Survey Equipment","name":"Survey Range Pole","price":89.99},
{"category":"Survey Equipment","name":"Prism Pole Carbon Fiber","price":199.99},
{"category":"Survey Equipment","name":"Construction Laser Level","price":799.99},
{"category":"Survey Equipment","name":"Survey Field Controller","price":2499.99},

# ==========================
# GREENHOUSE EQUIPMENT
# ==========================

{"category":"Greenhouse Equipment","name":"Commercial Greenhouse Tunnel","price":8999.99},
{"category":"Greenhouse Equipment","name":"Automatic Greenhouse Vent Opener","price":159.99},
{"category":"Greenhouse Equipment","name":"Greenhouse Shade Net","price":299.99},
{"category":"Greenhouse Equipment","name":"Greenhouse Drip Irrigation Kit","price":349.99},
{"category":"Greenhouse Equipment","name":"Greenhouse Exhaust Fan","price":449.99},
{"category":"Greenhouse Equipment","name":"Greenhouse Circulation Fan","price":229.99},
{"category":"Greenhouse Equipment","name":"Greenhouse Climate Controller","price":1399.99},
{"category":"Greenhouse Equipment","name":"Seed Germination Heating Mat","price":99.99},
{"category":"Greenhouse Equipment","name":"Automatic Misting System","price":699.99},
{"category":"Greenhouse Equipment","name":"Greenhouse Thermometer Hygrometer","price":49.99},

# ==========================
# DAIRY EQUIPMENT
# ==========================

{"category":"Dairy Equipment","name":"Automatic Milking Machine","price":4599.99},
{"category":"Dairy Equipment","name":"Bulk Milk Cooling Tank","price":8999.99},
{"category":"Dairy Equipment","name":"Milk Pasteurizer Machine","price":6499.99},
{"category":"Dairy Equipment","name":"Cream Separator Machine","price":1799.99},
{"category":"Dairy Equipment","name":"Milk Analyzer","price":1299.99},
{"category":"Dairy Equipment","name":"Portable Milk Can Stainless Steel","price":149.99},
{"category":"Dairy Equipment","name":"Milking Cluster Assembly","price":699.99},
{"category":"Dairy Equipment","name":"Vacuum Milking Pump","price":1599.99},
{"category":"Dairy Equipment","name":"Milk Storage Churn","price":249.99},
{"category":"Dairy Equipment","name":"Cow Milking Stall","price":2999.99},

# ==========================
# INDUSTRIAL PUMPS
# ==========================

{"category":"Industrial Pumps","name":"Centrifugal Water Pump","price":899.99},
{"category":"Industrial Pumps","name":"Submersible Sewage Pump","price":1199.99},
{"category":"Industrial Pumps","name":"Chemical Transfer Pump","price":1699.99},
{"category":"Industrial Pumps","name":"Diaphragm Air Pump","price":799.99},
{"category":"Industrial Pumps","name":"High Pressure Booster Pump","price":999.99},
{"category":"Industrial Pumps","name":"Gear Oil Transfer Pump","price":699.99},
{"category":"Industrial Pumps","name":"Slurry Pump Heavy Duty","price":2899.99},
{"category":"Industrial Pumps","name":"Peristaltic Metering Pump","price":1299.99},
{"category":"Industrial Pumps","name":"Vertical Multistage Pump","price":1899.99},
{"category":"Industrial Pumps","name":"Industrial Pump Control Panel","price":599.99},

# ==========================
# PNEUMATIC EQUIPMENT
# ==========================

{"category":"Pneumatic Equipment","name":"Pneumatic Impact Wrench","price":349.99},
{"category":"Pneumatic Equipment","name":"Air Ratchet Wrench","price":189.99},
{"category":"Pneumatic Equipment","name":"Pneumatic Nail Gun","price":299.99},
{"category":"Pneumatic Equipment","name":"Air Blow Gun Kit","price":49.99},
{"category":"Pneumatic Equipment","name":"Air Filter Regulator Lubricator","price":159.99},
{"category":"Pneumatic Equipment","name":"Pneumatic Hose Reel","price":249.99},
{"category":"Pneumatic Equipment","name":"Quick Connect Air Coupler Set","price":39.99},
{"category":"Pneumatic Equipment","name":"Compressed Air Dryer","price":2499.99},
{"category":"Pneumatic Equipment","name":"Pneumatic Grease Pump","price":599.99},
{"category":"Pneumatic Equipment","name":"Air Line Lubricator","price":79.99},


# ==========================
# INDUSTRIAL VALVES
# ==========================

{"category":"Industrial Valves","name":"Stainless Steel Ball Valve 2 Inch","price":129.99},
{"category":"Industrial Valves","name":"Cast Iron Gate Valve","price":199.99},
{"category":"Industrial Valves","name":"Industrial Butterfly Valve","price":249.99},
{"category":"Industrial Valves","name":"Globe Control Valve","price":449.99},
{"category":"Industrial Valves","name":"High Pressure Check Valve","price":179.99},
{"category":"Industrial Valves","name":"Pressure Relief Safety Valve","price":299.99},
{"category":"Industrial Valves","name":"Electric Actuated Ball Valve","price":699.99},
{"category":"Industrial Valves","name":"Pneumatic Butterfly Valve","price":649.99},
{"category":"Industrial Valves","name":"Industrial Needle Valve","price":149.99},
{"category":"Industrial Valves","name":"Steam Control Valve","price":549.99},

# ==========================
# INDUSTRIAL BEARINGS
# ==========================

{"category":"Industrial Bearings","name":"Deep Groove Ball Bearing Set","price":79.99},
{"category":"Industrial Bearings","name":"Taper Roller Bearing","price":99.99},
{"category":"Industrial Bearings","name":"Self Aligning Bearing","price":89.99},
{"category":"Industrial Bearings","name":"Pillow Block Bearing Unit","price":129.99},
{"category":"Industrial Bearings","name":"Linear Motion Bearing","price":69.99},
{"category":"Industrial Bearings","name":"Needle Roller Bearing","price":59.99},
{"category":"Industrial Bearings","name":"Spherical Roller Bearing","price":139.99},
{"category":"Industrial Bearings","name":"Thrust Ball Bearing","price":74.99},
{"category":"Industrial Bearings","name":"Bearing Puller Kit","price":159.99},
{"category":"Industrial Bearings","name":"Bearing Heater","price":599.99},

# ==========================
# CONVEYOR COMPONENTS
# ==========================

{"category":"Conveyor Components","name":"PVC Conveyor Belt Roll","price":599.99},
{"category":"Conveyor Components","name":"Conveyor Drive Roller","price":149.99},
{"category":"Conveyor Components","name":"Conveyor Idler Roller","price":89.99},
{"category":"Conveyor Components","name":"Conveyor Belt Scraper","price":129.99},
{"category":"Conveyor Components","name":"Motorized Conveyor Drum","price":799.99},
{"category":"Conveyor Components","name":"Conveyor Belt Fastener Kit","price":69.99},
{"category":"Conveyor Components","name":"Adjustable Conveyor Support Leg","price":119.99},
{"category":"Conveyor Components","name":"Conveyor Side Guide Rail","price":99.99},
{"category":"Conveyor Components","name":"Belt Tracking Roller","price":179.99},
{"category":"Conveyor Components","name":"Conveyor Belt Cleaner","price":159.99},

# ==========================
# INDUSTRIAL FASTENERS
# ==========================

{"category":"Industrial Fasteners","name":"Stainless Steel Hex Bolt Assortment","price":89.99},
{"category":"Industrial Fasteners","name":"Heavy Duty Anchor Bolt Set","price":59.99},
{"category":"Industrial Fasteners","name":"Industrial Threaded Rod","price":39.99},
{"category":"Industrial Fasteners","name":"Galvanized Hex Nut Kit","price":29.99},
{"category":"Industrial Fasteners","name":"Industrial Flat Washer Set","price":24.99},
{"category":"Industrial Fasteners","name":"Spring Lock Washer Pack","price":19.99},
{"category":"Industrial Fasteners","name":"Blind Rivet Assortment Kit","price":44.99},
{"category":"Industrial Fasteners","name":"Concrete Expansion Anchor","price":54.99},
{"category":"Industrial Fasteners","name":"U-Bolt Clamp Set","price":34.99},
{"category":"Industrial Fasteners","name":"Structural Steel Bolt Kit","price":109.99},

# ==========================
# INDUSTRIAL SENSORS
# ==========================

{"category":"Industrial Sensors","name":"Photoelectric Proximity Sensor","price":79.99},
{"category":"Industrial Sensors","name":"Inductive Proximity Sensor","price":49.99},
{"category":"Industrial Sensors","name":"Capacitive Proximity Sensor","price":59.99},
{"category":"Industrial Sensors","name":"Laser Distance Sensor","price":299.99},
{"category":"Industrial Sensors","name":"Industrial Temperature Sensor","price":69.99},
{"category":"Industrial Sensors","name":"Pressure Transmitter Sensor","price":199.99},
{"category":"Industrial Sensors","name":"Flow Rate Sensor","price":149.99},
{"category":"Industrial Sensors","name":"Rotary Encoder Sensor","price":179.99},
{"category":"Industrial Sensors","name":"Ultrasonic Level Sensor","price":349.99},
{"category":"Industrial Sensors","name":"Vibration Monitoring Sensor","price":249.99},



# ==========================
# OIL & GAS EQUIPMENT
# ==========================

{"category":"Oil & Gas Equipment","name":"Digital Oil Flow Meter","price":1299.99},
{"category":"Oil & Gas Equipment","name":"Pipeline Pig Launcher","price":18999.99},
{"category":"Oil & Gas Equipment","name":"Pipeline Leak Detector","price":3499.99},
{"category":"Oil & Gas Equipment","name":"Flange Alignment Tool","price":899.99},
{"category":"Oil & Gas Equipment","name":"Portable Gas Compressor","price":7499.99},
{"category":"Oil & Gas Equipment","name":"Gas Pressure Regulator Station","price":4299.99},
{"category":"Oil & Gas Equipment","name":"Pipeline Isolation Plug","price":1499.99},
{"category":"Oil & Gas Equipment","name":"Industrial Fuel Transfer Pump","price":1899.99},
{"category":"Oil & Gas Equipment","name":"Explosion Proof Junction Box","price":399.99},
{"category":"Oil & Gas Equipment","name":"Oil Sampling Pump Kit","price":599.99},

# ==========================
# MINING EQUIPMENT
# ==========================

{"category":"Mining Equipment","name":"Rock Core Drilling Machine","price":12999.99},
{"category":"Mining Equipment","name":"Portable Rock Crusher","price":17999.99},
{"category":"Mining Equipment","name":"Mine Ventilation Fan","price":5499.99},
{"category":"Mining Equipment","name":"Underground Mining Helmet","price":199.99},
{"category":"Mining Equipment","name":"Mining Headlamp Rechargeable","price":89.99},
{"category":"Mining Equipment","name":"Ore Sample Splitter","price":1299.99},
{"category":"Mining Equipment","name":"Hydraulic Rock Breaker","price":21999.99},
{"category":"Mining Equipment","name":"Mining Dust Collector","price":4999.99},
{"category":"Mining Equipment","name":"Geological Hammer Professional","price":79.99},
{"category":"Mining Equipment","name":"Mining Safety Harness","price":249.99},

# ==========================
# ROBOTICS EQUIPMENT
# ==========================

{"category":"Robotics Equipment","name":"6 Axis Industrial Robot Arm","price":28999.99},
{"category":"Robotics Equipment","name":"Collaborative Robot Arm","price":21999.99},
{"category":"Robotics Equipment","name":"Robot End Effector Gripper","price":1999.99},
{"category":"Robotics Equipment","name":"Autonomous Mobile Robot","price":15999.99},
{"category":"Robotics Equipment","name":"Robot Vision Camera System","price":4999.99},
{"category":"Robotics Equipment","name":"Servo Motor Controller","price":699.99},
{"category":"Robotics Equipment","name":"Industrial Robot Teach Pendant","price":1799.99},
{"category":"Robotics Equipment","name":"Linear Motion Robot Module","price":2899.99},
{"category":"Robotics Equipment","name":"Robot Safety Fence Panel","price":799.99},
{"category":"Robotics Equipment","name":"Robot Control Cabinet","price":3999.99},

# ==========================
# AUTOMATION EQUIPMENT
# ==========================

{"category":"Automation Equipment","name":"Programmable Logic Controller PLC","price":1199.99},
{"category":"Automation Equipment","name":"Industrial HMI Touch Panel","price":899.99},
{"category":"Automation Equipment","name":"Variable Frequency Drive 15kW","price":999.99},
{"category":"Automation Equipment","name":"Industrial Servo Drive","price":1499.99},
{"category":"Automation Equipment","name":"DIN Rail Power Supply","price":149.99},
{"category":"Automation Equipment","name":"Industrial Relay Module","price":99.99},
{"category":"Automation Equipment","name":"Control Panel Enclosure","price":499.99},
{"category":"Automation Equipment","name":"Industrial Ethernet Switch","price":599.99},
{"category":"Automation Equipment","name":"Machine Safety Relay","price":249.99},
{"category":"Automation Equipment","name":"Motor Starter Contactor","price":129.99},

# ==========================
# FIRE FIGHTING EQUIPMENT
# ==========================

{"category":"Fire Fighting Equipment","name":"Fire Hose Reel Cabinet","price":899.99},
{"category":"Fire Fighting Equipment","name":"Fire Hydrant Valve","price":399.99},
{"category":"Fire Fighting Equipment","name":"Fire Hose Nozzle","price":149.99},
{"category":"Fire Fighting Equipment","name":"Fire Blanket 1.8m x 1.8m","price":59.99},
{"category":"Fire Fighting Equipment","name":"Self Contained Breathing Apparatus","price":2499.99},
{"category":"Fire Fighting Equipment","name":"Firefighter Protective Suit","price":999.99},
{"category":"Fire Fighting Equipment","name":"Firefighter Helmet","price":299.99},
{"category":"Fire Fighting Equipment","name":"Portable Fire Water Pump","price":1799.99},
{"category":"Fire Fighting Equipment","name":"Fire Escape Ladder","price":199.99},
{"category":"Fire Fighting Equipment","name":"Fire Hose Coupling Set","price":129.99},


# ==========================
# COFFEE SHOP EQUIPMENT
# ==========================

{"category":"Coffee Shop Equipment","name":"Commercial Espresso Machine 2 Group","price":6499.99},
{"category":"Coffee Shop Equipment","name":"Professional Coffee Grinder","price":1499.99},
{"category":"Coffee Shop Equipment","name":"Automatic Coffee Bean Roaster","price":7999.99},
{"category":"Coffee Shop Equipment","name":"Commercial Coffee Brewer","price":1299.99},
{"category":"Coffee Shop Equipment","name":"Coffee Bean Storage Hopper","price":199.99},
{"category":"Coffee Shop Equipment","name":"Knock Box Drawer","price":99.99},
{"category":"Coffee Shop Equipment","name":"Automatic Milk Frother","price":699.99},
{"category":"Coffee Shop Equipment","name":"Coffee Cup Warmer","price":299.99},
{"category":"Coffee Shop Equipment","name":"Cold Brew Coffee System","price":899.99},
{"category":"Coffee Shop Equipment","name":"Commercial Coffee Tamper Station","price":149.99},

# ==========================
# FAST FOOD EQUIPMENT
# ==========================

{"category":"Fast Food Equipment","name":"Commercial Deep Fryer Double Tank","price":1699.99},
{"category":"Fast Food Equipment","name":"Hamburger Patty Press","price":249.99},
{"category":"Fast Food Equipment","name":"Commercial Hot Dog Roller","price":499.99},
{"category":"Fast Food Equipment","name":"French Fries Warmer","price":699.99},
{"category":"Fast Food Equipment","name":"Chicken Pressure Fryer","price":4999.99},
{"category":"Fast Food Equipment","name":"Commercial Nacho Cheese Warmer","price":349.99},
{"category":"Fast Food Equipment","name":"Hot Food Display Cabinet","price":1199.99},
{"category":"Fast Food Equipment","name":"Commercial Sandwich Press","price":699.99},
{"category":"Fast Food Equipment","name":"Automatic French Fry Cutter","price":299.99},
{"category":"Fast Food Equipment","name":"Commercial Bun Toaster","price":899.99},

# ==========================
# HOTEL FURNITURE
# ==========================

{"category":"Hotel Furniture","name":"Luxury Hotel Bed Frame","price":1299.99},
{"category":"Hotel Furniture","name":"Hotel Bedside Table","price":249.99},
{"category":"Hotel Furniture","name":"Hotel Wardrobe Cabinet","price":899.99},
{"category":"Hotel Furniture","name":"Hotel Luggage Rack","price":149.99},
{"category":"Hotel Furniture","name":"Hotel Writing Desk","price":499.99},
{"category":"Hotel Furniture","name":"Hotel Lounge Chair","price":599.99},
{"category":"Hotel Furniture","name":"Hotel Reception Sofa","price":1499.99},
{"category":"Hotel Furniture","name":"Hotel Mini Bar Cabinet","price":699.99},
{"category":"Hotel Furniture","name":"Hotel Vanity Mirror","price":299.99},
{"category":"Hotel Furniture","name":"Hotel Room Safe Cabinet","price":349.99},

# ==========================
# SCHOOL FURNITURE
# ==========================

{"category":"School Furniture","name":"Adjustable Student Desk","price":129.99},
{"category":"School Furniture","name":"Classroom Student Chair","price":69.99},
{"category":"School Furniture","name":"Teacher Office Desk","price":399.99},
{"category":"School Furniture","name":"Mobile Classroom Bookshelf","price":299.99},
{"category":"School Furniture","name":"Science Laboratory Stool","price":119.99},
{"category":"School Furniture","name":"School Library Shelf","price":599.99},
{"category":"School Furniture","name":"Double Sided Whiteboard","price":499.99},
{"category":"School Furniture","name":"Kindergarten Activity Table","price":249.99},
{"category":"School Furniture","name":"School Lockable Storage Cabinet","price":449.99},
{"category":"School Furniture","name":"Teacher Podium Desk","price":549.99},

# ==========================
# MEDICAL FURNITURE
# ==========================

{"category":"Medical Furniture","name":"Electric Hospital Bed","price":2499.99},
{"category":"Medical Furniture","name":"Patient Bedside Locker","price":299.99},
{"category":"Medical Furniture","name":"Examination Couch","price":699.99},
{"category":"Medical Furniture","name":"Medical Instrument Trolley","price":349.99},
{"category":"Medical Furniture","name":"Medical Dressing Trolley","price":399.99},
{"category":"Medical Furniture","name":"Stainless Steel Mayo Table","price":249.99},
{"category":"Medical Furniture","name":"Hospital Overbed Table","price":229.99},
{"category":"Medical Furniture","name":"Medical Waiting Room Bench","price":499.99},
{"category":"Medical Furniture","name":"Medicine Storage Cabinet","price":799.99},
{"category":"Medical Furniture","name":"Medical Privacy Screen","price":199.99},




# ==========================
# AMBULANCE EQUIPMENT
# ==========================

{"category":"Ambulance Equipment","name":"Automatic Ambulance Stretcher","price":3499.99},
{"category":"Ambulance Equipment","name":"Portable Emergency Ventilator","price":4999.99},
{"category":"Ambulance Equipment","name":"Emergency Spine Board","price":399.99},
{"category":"Ambulance Equipment","name":"Foldable Scoop Stretcher","price":699.99},
{"category":"Ambulance Equipment","name":"Vacuum Splint Set","price":499.99},
{"category":"Ambulance Equipment","name":"Portable Suction Unit","price":899.99},
{"category":"Ambulance Equipment","name":"Emergency Trauma Bag","price":249.99},
{"category":"Ambulance Equipment","name":"Ambulance Oxygen Cylinder Kit","price":799.99},
{"category":"Ambulance Equipment","name":"Head Immobilizer","price":129.99},
{"category":"Ambulance Equipment","name":"Emergency Defibrillator Cabinet","price":599.99},

# ==========================
# EMERGENCY RESCUE EQUIPMENT
# ==========================

{"category":"Emergency Rescue Equipment","name":"Hydraulic Rescue Cutter","price":8499.99},
{"category":"Emergency Rescue Equipment","name":"Hydraulic Rescue Spreader","price":8999.99},
{"category":"Emergency Rescue Equipment","name":"Rescue Tripod System","price":1499.99},
{"category":"Emergency Rescue Equipment","name":"Confined Space Winch","price":1999.99},
{"category":"Emergency Rescue Equipment","name":"Search and Rescue Backpack","price":399.99},
{"category":"Emergency Rescue Equipment","name":"Inflatable Rescue Air Bag","price":2999.99},
{"category":"Emergency Rescue Equipment","name":"Portable Rescue Lighting Tower","price":2499.99},
{"category":"Emergency Rescue Equipment","name":"Water Rescue Throw Bag","price":89.99},
{"category":"Emergency Rescue Equipment","name":"Rescue Rope Kit","price":299.99},
{"category":"Emergency Rescue Equipment","name":"Emergency Rescue Basket Stretcher","price":1499.99},

# ==========================
# AUTO DETAILING EQUIPMENT
# ==========================

{"category":"Auto Detailing Equipment","name":"Dual Action Car Polisher","price":299.99},
{"category":"Auto Detailing Equipment","name":"Paint Thickness Gauge","price":199.99},
{"category":"Auto Detailing Equipment","name":"Interior Steam Cleaner","price":499.99},
{"category":"Auto Detailing Equipment","name":"Car Detailing Air Blower","price":249.99},
{"category":"Auto Detailing Equipment","name":"Foam Wash Cannon Kit","price":129.99},
{"category":"Auto Detailing Equipment","name":"Ceramic Coating Application Kit","price":89.99},
{"category":"Auto Detailing Equipment","name":"Professional Detailing Creeper Seat","price":179.99},
{"category":"Auto Detailing Equipment","name":"Microfiber Drying Towel Pack","price":39.99},
{"category":"Auto Detailing Equipment","name":"Wheel Detailing Brush Set","price":49.99},
{"category":"Auto Detailing Equipment","name":"Car Interior Detailing Vacuum","price":349.99},

# ==========================
# FISHING EQUIPMENT
# ==========================

{"category":"Fishing Equipment","name":"Offshore Spinning Reel","price":299.99},
{"category":"Fishing Equipment","name":"Carbon Fiber Fishing Rod","price":199.99},
{"category":"Fishing Equipment","name":"Fishing Tackle Backpack","price":99.99},
{"category":"Fishing Equipment","name":"Electronic Fish Bite Alarm","price":69.99},
{"category":"Fishing Equipment","name":"Fishing Landing Net","price":79.99},
{"category":"Fishing Equipment","name":"Fishing Rod Holder","price":49.99},
{"category":"Fishing Equipment","name":"Trolling Motor Battery","price":399.99},
{"category":"Fishing Equipment","name":"Fishing Lure Assortment Kit","price":59.99},
{"category":"Fishing Equipment","name":"Portable Fish Cleaning Table","price":249.99},
{"category":"Fishing Equipment","name":"Fishing Tackle Storage Box","price":44.99},

# ==========================
# MOTORCYCLE ACCESSORIES
# ==========================

{"category":"Motorcycle Accessories","name":"Motorcycle Bluetooth Helmet","price":399.99},
{"category":"Motorcycle Accessories","name":"Motorcycle Aluminum Top Box","price":349.99},
{"category":"Motorcycle Accessories","name":"Motorcycle Side Pannier Set","price":599.99},
{"category":"Motorcycle Accessories","name":"Motorcycle Phone Mount","price":39.99},
{"category":"Motorcycle Accessories","name":"Motorcycle Tank Bag","price":99.99},
{"category":"Motorcycle Accessories","name":"Motorcycle Riding Gloves","price":69.99},
{"category":"Motorcycle Accessories","name":"Motorcycle Crash Bar","price":199.99},
{"category":"Motorcycle Accessories","name":"Motorcycle Chain Maintenance Kit","price":59.99},
{"category":"Motorcycle Accessories","name":"Motorcycle LED Auxiliary Lights","price":149.99},
{"category":"Motorcycle Accessories","name":"Motorcycle Wheel Stand","price":179.99},



# ==========================
# CAMPING ACCESSORIES
# ==========================

{"category":"Camping Accessories","name":"Portable Camping Shower","price":99.99},
{"category":"Camping Accessories","name":"Waterproof Camping Tarp","price":89.99},
{"category":"Camping Accessories","name":"Folding Camp Kitchen Table","price":199.99},
{"category":"Camping Accessories","name":"Portable Fire Pit","price":249.99},
{"category":"Camping Accessories","name":"Camping Cookware Hanging Rack","price":59.99},
{"category":"Camping Accessories","name":"Rechargeable Camping Fan","price":79.99},
{"category":"Camping Accessories","name":"Portable Water Container 20L","price":39.99},
{"category":"Camping Accessories","name":"Camping Hammock with Mosquito Net","price":69.99},
{"category":"Camping Accessories","name":"Collapsible Camping Sink","price":49.99},
{"category":"Camping Accessories","name":"Emergency Survival Kit","price":129.99},

# ==========================
# HUNTING EQUIPMENT
# ==========================

{"category":"Hunting Equipment","name":"Hunting Backpack 45L","price":179.99},
{"category":"Hunting Equipment","name":"Camouflage Hunting Blind","price":299.99},
{"category":"Hunting Equipment","name":"Game Trail Camera 4K","price":249.99},
{"category":"Hunting Equipment","name":"Laser Rangefinder for Hunting","price":399.99},
{"category":"Hunting Equipment","name":"Portable Tree Stand","price":499.99},
{"category":"Hunting Equipment","name":"Game Call Electronic Device","price":149.99},
{"category":"Hunting Equipment","name":"Binocular Harness Chest Pack","price":79.99},
{"category":"Hunting Equipment","name":"Field Dressing Knife Set","price":99.99},
{"category":"Hunting Equipment","name":"Wildlife Decoy Set","price":129.99},
{"category":"Hunting Equipment","name":"Hunting Seat Cushion","price":39.99},

# ==========================
# IRRIGATION EQUIPMENT
# ==========================

{"category":"Irrigation Equipment","name":"Center Pivot Irrigation System","price":35999.99},
{"category":"Irrigation Equipment","name":"Agricultural Drip Irrigation Kit","price":699.99},
{"category":"Irrigation Equipment","name":"Irrigation Sprinkler Controller","price":349.99},
{"category":"Irrigation Equipment","name":"PVC Irrigation Pipe Roll","price":299.99},
{"category":"Irrigation Equipment","name":"Rain Gun Irrigation Sprinkler","price":799.99},
{"category":"Irrigation Equipment","name":"Water Pump Irrigation Controller","price":449.99},
{"category":"Irrigation Equipment","name":"Irrigation Solenoid Valve","price":99.99},
{"category":"Irrigation Equipment","name":"Drip Tape Roll 1000m","price":159.99},
{"category":"Irrigation Equipment","name":"Fertilizer Injection Pump","price":499.99},
{"category":"Irrigation Equipment","name":"Water Flow Irrigation Meter","price":189.99},

# ==========================
# GEOLOGY EQUIPMENT
# ==========================

{"category":"Geology Equipment","name":"Professional Rock Hammer","price":69.99},
{"category":"Geology Equipment","name":"Geological Sample Bag Set","price":39.99},
{"category":"Geology Equipment","name":"Handheld Mineral Analyzer","price":8999.99},
{"category":"Geology Equipment","name":"Portable Core Sample Box","price":129.99},
{"category":"Geology Equipment","name":"Geology Compass Clinometer","price":199.99},
{"category":"Geology Equipment","name":"Rock Sample Storage Cabinet","price":699.99},
{"category":"Geology Equipment","name":"Geological Field Notebook Kit","price":49.99},
{"category":"Geology Equipment","name":"Pocket Magnifier Loupe 20x","price":24.99},
{"category":"Geology Equipment","name":"Portable UV Mineral Lamp","price":119.99},
{"category":"Geology Equipment","name":"Mineral Hardness Test Kit","price":79.99},

# ==========================
# MATERIAL HANDLING EQUIPMENT
# ==========================

{"category":"Material Handling Equipment","name":"Electric Drum Lifter","price":3499.99},
{"category":"Material Handling Equipment","name":"Forklift Drum Grab Attachment","price":1199.99},
{"category":"Material Handling Equipment","name":"Heavy Duty Hand Truck","price":249.99},
{"category":"Material Handling Equipment","name":"Scissor Lift Table Cart","price":999.99},
{"category":"Material Handling Equipment","name":"Platform Hand Truck","price":329.99},
{"category":"Material Handling Equipment","name":"Hydraulic Drum Truck","price":699.99},
{"category":"Material Handling Equipment","name":"Industrial Roller Skate Set","price":399.99},
{"category":"Material Handling Equipment","name":"Machine Moving Dolly","price":549.99},
{"category":"Material Handling Equipment","name":"Vacuum Glass Lifter","price":1499.99},
{"category":"Material Handling Equipment","name":"Adjustable Lifting Sling Set","price":189.99},


# ==========================
# 3D SCANNING EQUIPMENT
# ==========================

{"category":"3D Scanning Equipment","name":"Handheld 3D Laser Scanner","price":12999.99},
{"category":"3D Scanning Equipment","name":"Desktop 3D Scanner","price":4999.99},
{"category":"3D Scanning Equipment","name":"Industrial Blue Light Scanner","price":24999.99},
{"category":"3D Scanning Equipment","name":"Portable 3D Scanning Turntable","price":699.99},
{"category":"3D Scanning Equipment","name":"3D Scanner Calibration Board","price":249.99},
{"category":"3D Scanning Equipment","name":"Photogrammetry Camera Rig","price":3999.99},
{"category":"3D Scanning Equipment","name":"Industrial Scan Marker Set","price":79.99},
{"category":"3D Scanning Equipment","name":"3D Scanning Tripod Kit","price":349.99},
{"category":"3D Scanning Equipment","name":"3D Scan Calibration Target","price":129.99},
{"category":"3D Scanning Equipment","name":"Portable LiDAR Scanner","price":18999.99},

# ==========================
# COMMERCIAL BAKERY EQUIPMENT
# ==========================

{"category":"Commercial Bakery Equipment","name":"Rotary Rack Oven","price":18999.99},
{"category":"Commercial Bakery Equipment","name":"Automatic Dough Divider","price":6499.99},
{"category":"Commercial Bakery Equipment","name":"Dough Sheeter Machine","price":7499.99},
{"category":"Commercial Bakery Equipment","name":"Spiral Dough Mixer 50kg","price":5299.99},
{"category":"Commercial Bakery Equipment","name":"Commercial Bread Slicer","price":2199.99},
{"category":"Commercial Bakery Equipment","name":"Planetary Cake Mixer 30L","price":2899.99},
{"category":"Commercial Bakery Equipment","name":"Bread Proofer Cabinet","price":3299.99},
{"category":"Commercial Bakery Equipment","name":"Baguette Baking Tray Set","price":249.99},
{"category":"Commercial Bakery Equipment","name":"Automatic Dough Rounder","price":5999.99},
{"category":"Commercial Bakery Equipment","name":"Bakery Cooling Conveyor","price":8999.99},

# ==========================
# WINERY EQUIPMENT
# ==========================

{"category":"Winery Equipment","name":"Stainless Steel Wine Fermentation Tank","price":12999.99},
{"category":"Winery Equipment","name":"Hydraulic Wine Press","price":7999.99},
{"category":"Winery Equipment","name":"Grape Destemming Machine","price":6999.99},
{"category":"Winery Equipment","name":"Wine Bottle Corking Machine","price":1999.99},
{"category":"Winery Equipment","name":"Wine Bottle Filling Machine","price":3999.99},
{"category":"Winery Equipment","name":"Wine Filter System","price":2799.99},
{"category":"Winery Equipment","name":"Wine Barrel Rack","price":799.99},
{"category":"Winery Equipment","name":"Digital Wine Refractometer","price":199.99},
{"category":"Winery Equipment","name":"Wine Transfer Pump","price":1499.99},
{"category":"Winery Equipment","name":"Wine Aging Oak Barrel","price":899.99},

# ==========================
# COMMERCIAL CLEANING ACCESSORIES
# ==========================

{"category":"Commercial Cleaning Accessories","name":"Floor Scrubbing Pad Set","price":89.99},
{"category":"Commercial Cleaning Accessories","name":"Industrial Mop Handle","price":24.99},
{"category":"Commercial Cleaning Accessories","name":"Microfiber Dust Mop Kit","price":59.99},
{"category":"Commercial Cleaning Accessories","name":"Janitorial Warning Sign","price":19.99},
{"category":"Commercial Cleaning Accessories","name":"Cleaning Chemical Dispenser","price":149.99},
{"category":"Commercial Cleaning Accessories","name":"Commercial Spray Bottle Set","price":29.99},
{"category":"Commercial Cleaning Accessories","name":"Heavy Duty Floor Squeegee","price":39.99},
{"category":"Commercial Cleaning Accessories","name":"Industrial Cleaning Brush Kit","price":49.99},
{"category":"Commercial Cleaning Accessories","name":"Commercial Dust Pan Set","price":34.99},
{"category":"Commercial Cleaning Accessories","name":"Cleaning Supply Storage Caddy","price":44.99},

# ==========================
# AVIATION ACCESSORIES
# ==========================

{"category":"Aviation Accessories","name":"Pilot Flight Bag","price":199.99},
{"category":"Aviation Accessories","name":"Aircraft Wheel Chock","price":149.99},
{"category":"Aviation Accessories","name":"Aircraft Tow Bar","price":899.99},
{"category":"Aviation Accessories","name":"Aviation Headset","price":799.99},
{"category":"Aviation Accessories","name":"Portable Aircraft Battery Charger","price":1499.99},
{"category":"Aviation Accessories","name":"Aircraft Pitot Tube Cover","price":79.99},
{"category":"Aviation Accessories","name":"Aircraft Tie Down Kit","price":129.99},
{"category":"Aviation Accessories","name":"Aircraft Engine Cover Set","price":349.99},
{"category":"Aviation Accessories","name":"Aircraft Marshalling Wand Set","price":99.99},
{"category":"Aviation Accessories","name":"Portable Runway Light","price":499.99},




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



