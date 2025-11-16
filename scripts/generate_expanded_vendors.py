"""
Generate expanded Indian vendor training data (50+ vendors, 2000+ examples)
Based on web research of most popular Indian brands in 2024-2025
"""
import json
import random
from datetime import datetime, timedelta
from pathlib import Path

# Expanded Indian Vendors from web research (50+ brands)
INDIAN_VENDORS = {
    # FOOD DELIVERY & DINING
    "Zomato": {
        "category": "dining",
        "variations": ["zomato", "ZOMATO", "Zomato.com", "zmato", "Zomato India", "Zomato Order"],
        "avg_amount": 350,
        "currency": "INR"
    },
    "Swiggy": {
        "category": "dining",
        "variations": ["swiggy", "SWIGGY", "Swiggy.in", "swigy", "Swiggy Food", "Swiggy Order"],
        "avg_amount": 400,
        "currency": "INR"
    },
    "EatSure": {
        "category": "dining",
        "variations": ["eatsure", "EATSURE", "EatSure Order"],
        "avg_amount": 300,
        "currency": "INR"
    },
    "Dominos": {
        "category": "dining",
        "variations": ["dominos", "DOMINOS", "Domino's Pizza", "Dominos India"],
        "avg_amount": 450,
        "currency": "INR"
    },
    "McDonald's": {
        "category": "dining",
        "variations": ["mcdonalds", "MCDONALDS", "McDonald's India", "McD"],
        "avg_amount": 350,
        "currency": "INR"
    },
    "KFC": {
        "category": "dining",
        "variations": ["kfc", "KFC", "KFC India", "Kentucky Fried Chicken"],
        "avg_amount": 400,
        "currency": "INR"
    },
    "Burger King": {
        "category": "dining",
        "variations": ["burger king", "BURGER KING", "BK India"],
        "avg_amount": 320,
        "currency": "INR"
    },
    "Pizza Hut": {
        "category": "dining",
        "variations": ["pizza hut", "PIZZA HUT", "Pizza Hut India"],
        "avg_amount": 500,
        "currency": "INR"
    },

    # QUICK COMMERCE & GROCERIES
    "BigBasket": {
        "category": "groceries",
        "variations": ["bigbasket", "BIGBASKET", "BigBasket.com", "big basket", "BB Now"],
        "avg_amount": 1500,
        "currency": "INR"
    },
    "Blinkit": {
        "category": "groceries",
        "variations": ["blinkit", "BLINKIT", "Grofers", "Blinkit Instant"],
        "avg_amount": 800,
        "currency": "INR"
    },
    "Zepto": {
        "category": "groceries",
        "variations": ["zepto", "ZEPTO", "Zepto 10min"],
        "avg_amount": 600,
        "currency": "INR"
    },
    "Swiggy Instamart": {
        "category": "groceries",
        "variations": ["instamart", "INSTAMART", "Swiggy Instamart", "Swiggy Grocery"],
        "avg_amount": 700,
        "currency": "INR"
    },
    "Dunzo": {
        "category": "groceries",
        "variations": ["dunzo", "DUNZO", "Dunzo Daily"],
        "avg_amount": 500,
        "currency": "INR"
    },
    "JioMart": {
        "category": "groceries",
        "variations": ["jiomart", "JIOMART", "JioMart Order"],
        "avg_amount": 1200,
        "currency": "INR"
    },
    "DMart Ready": {
        "category": "groceries",
        "variations": ["dmart ready", "DMART READY", "D-Mart"],
        "avg_amount": 1400,
        "currency": "INR"
    },

    # E-COMMERCE & SHOPPING
    "Amazon India": {
        "category": "shopping",
        "variations": ["amazon", "AMAZON", "Amazon.in", "amzn", "Amazon India"],
        "avg_amount": 1800,
        "currency": "INR"
    },
    "Flipkart": {
        "category": "shopping",
        "variations": ["flipkart", "FLIPKART", "Flipkart.com", "FK"],
        "avg_amount": 1200,
        "currency": "INR"
    },
    "Myntra": {
        "category": "shopping",
        "variations": ["myntra", "MYNTRA", "Myntra Fashion"],
        "avg_amount": 2000,
        "currency": "INR"
    },
    "Meesho": {
        "category": "shopping",
        "variations": ["meesho", "MEESHO", "Meesho Order"],
        "avg_amount": 600,
        "currency": "INR"
    },
    "Ajio": {
        "category": "shopping",
        "variations": ["ajio", "AJIO", "AJIO.com"],
        "avg_amount": 1800,
        "currency": "INR"
    },
    "Nykaa": {
        "category": "shopping",
        "variations": ["nykaa", "NYKAA", "Nykaa.com", "Nykaa Fashion"],
        "avg_amount": 1500,
        "currency": "INR"
    },
    "Snapdeal": {
        "category": "shopping",
        "variations": ["snapdeal", "SNAPDEAL", "Snapdeal.com"],
        "avg_amount": 900,
        "currency": "INR"
    },
    "Tata CLiQ": {
        "category": "shopping",
        "variations": ["tata cliq", "TATA CLIQ", "TataCLiQ"],
        "avg_amount": 1600,
        "currency": "INR"
    },

    # TRANSPORTATION
    "Ola": {
        "category": "transportation",
        "variations": ["ola", "OLA", "Ola Cabs", "Ola Ride"],
        "avg_amount": 150,
        "currency": "INR"
    },
    "Uber India": {
        "category": "transportation",
        "variations": ["uber", "UBER", "Uber India", "Uber Ride"],
        "avg_amount": 200,
        "currency": "INR"
    },
    "Rapido": {
        "category": "transportation",
        "variations": ["rapido", "RAPIDO", "Rapido Bike"],
        "avg_amount": 80,
        "currency": "INR"
    },
    "Namma Yatri": {
        "category": "transportation",
        "variations": ["namma yatri", "NAMMA YATRI", "NY Auto"],
        "avg_amount": 100,
        "currency": "INR"
    },
    "BluSmart": {
        "category": "transportation",
        "variations": ["blusmart", "BLUSMART", "BluSmart EV"],
        "avg_amount": 180,
        "currency": "INR"
    },
    "InDrive": {
        "category": "transportation",
        "variations": ["indrive", "INDRIVE", "InDrive Ride"],
        "avg_amount": 120,
        "currency": "INR"
    },

    # FINTECH & PAYMENTS
    "Paytm": {
        "category": "utilities",
        "variations": ["paytm", "PAYTM", "Paytm Payment"],
        "avg_amount": 500,
        "currency": "INR"
    },
    "PhonePe": {
        "category": "utilities",
        "variations": ["phonepe", "PHONEPE", "PhonePe UPI"],
        "avg_amount": 600,
        "currency": "INR"
    },
    "GooglePay": {
        "category": "utilities",
        "variations": ["googlepay", "GOOGLEPAY", "Google Pay", "GPay"],
        "avg_amount": 550,
        "currency": "INR"
    },
    "MobiKwik": {
        "category": "utilities",
        "variations": ["mobikwik", "MOBIKWIK", "MobiKwik Wallet"],
        "avg_amount": 400,
        "currency": "INR"
    },
    "Freecharge": {
        "category": "utilities",
        "variations": ["freecharge", "FREECHARGE"],
        "avg_amount": 350,
        "currency": "INR"
    },
    "Amazon Pay": {
        "category": "utilities",
        "variations": ["amazon pay", "AMAZON PAY", "AmazonPay"],
        "avg_amount": 500,
        "currency": "INR"
    },
    "CRED": {
        "category": "utilities",
        "variations": ["cred", "CRED", "CRED Pay"],
        "avg_amount": 800,
        "currency": "INR"
    },

    # HEALTHCARE
    "Apollo Pharmacy": {
        "category": "healthcare",
        "variations": ["apollo pharmacy", "APOLLO", "Apollo 24/7", "Apollo Medicines"],
        "avg_amount": 600,
        "currency": "INR"
    },
    "1mg": {
        "category": "healthcare",
        "variations": ["1mg", "1MG", "Tata 1mg", "onemg"],
        "avg_amount": 550,
        "currency": "INR"
    },
    "PharmEasy": {
        "category": "healthcare",
        "variations": ["pharmeasy", "PHARMEASY", "PharmEasy Order"],
        "avg_amount": 650,
        "currency": "INR"
    },
    "Netmeds": {
        "category": "healthcare",
        "variations": ["netmeds", "NETMEDS", "Netmeds Order"],
        "avg_amount": 580,
        "currency": "INR"
    },
    "MedLife": {
        "category": "healthcare",
        "variations": ["medlife", "MEDLIFE", "MedLife Order"],
        "avg_amount": 620,
        "currency": "INR"
    },

    # ENTERTAINMENT
    "BookMyShow": {
        "category": "entertainment",
        "variations": ["bookmyshow", "BOOKMYSHOW", "BMS", "BookMyShow Ticket"],
        "avg_amount": 400,
        "currency": "INR"
    },
    "PVR INOX": {
        "category": "entertainment",
        "variations": ["pvr inox", "PVR INOX", "PVR", "INOX"],
        "avg_amount": 450,
        "currency": "INR"
    },
    "Netflix": {
        "category": "entertainment",
        "variations": ["netflix", "NETFLIX", "Netflix India"],
        "avg_amount": 649,
        "currency": "INR"
    },
    "Amazon Prime": {
        "category": "entertainment",
        "variations": ["amazon prime", "AMAZON PRIME", "Prime Video"],
        "avg_amount": 299,
        "currency": "INR"
    },
    "Disney+ Hotstar": {
        "category": "entertainment",
        "variations": ["hotstar", "HOTSTAR", "Disney+ Hotstar", "Disney Hotstar"],
        "avg_amount": 499,
        "currency": "INR"
    },
    "Jio Cinema": {
        "category": "entertainment",
        "variations": ["jio cinema", "JIO CINEMA", "JioCinema"],
        "avg_amount": 29,
        "currency": "INR"
    },
    "ZEE5": {
        "category": "entertainment",
        "variations": ["zee5", "ZEE5", "Zee 5"],
        "avg_amount": 299,
        "currency": "INR"
    },
    "Sony LIV": {
        "category": "entertainment",
        "variations": ["sony liv", "SONY LIV", "SonyLIV"],
        "avg_amount": 299,
        "currency": "INR"
    },

    # TRAVEL
    "MakeMyTrip": {
        "category": "travel",
        "variations": ["makemytrip", "MAKEMYTRIP", "MakeMyTrip.com", "MMT"],
        "avg_amount": 5000,
        "currency": "INR"
    },
    "Goibibo": {
        "category": "travel",
        "variations": ["goibibo", "GOIBIBO", "Goibibo.com"],
        "avg_amount": 4500,
        "currency": "INR"
    },
    "IRCTC": {
        "category": "travel",
        "variations": ["irctc", "IRCTC", "Indian Railways"],
        "avg_amount": 800,
        "currency": "INR"
    },
    "OYO": {
        "category": "travel",
        "variations": ["oyo", "OYO", "OYO Rooms"],
        "avg_amount": 1200,
        "currency": "INR"
    },
    "EaseMyTrip": {
        "category": "travel",
        "variations": ["easemytrip", "EASEMYTRIP", "EaseMyTrip.com"],
        "avg_amount": 4000,
        "currency": "INR"
    },

    # TELECOM
    "Jio": {
        "category": "utilities",
        "variations": ["jio", "JIO", "Reliance Jio", "Jio Recharge"],
        "avg_amount": 299,
        "currency": "INR"
    },
    "Airtel": {
        "category": "utilities",
        "variations": ["airtel", "AIRTEL", "Airtel Recharge", "Bharti Airtel"],
        "avg_amount": 319,
        "currency": "INR"
    },
    "Vi": {
        "category": "utilities",
        "variations": ["vi", "VI", "Vodafone Idea", "Vodafone"],
        "avg_amount": 299,
        "currency": "INR"
    },
}

RECEIPT_TEMPLATES = [
    "Thank you for your purchase from {vendor}\n\nDate: {date}\n\nSubtotal: ₹{subtotal}\nTax (18%): ₹{tax}\nTotal: ₹{total}",
    "{vendor} Receipt\n\nOrder Date: {date}\nAmount Paid: ₹{total}\n\nThank you for choosing us!",
    "Order Confirmation - {vendor}\n\n{date}\n\nItems Total: ₹{subtotal}\nGST: ₹{tax}\nGrand Total: ₹{total}",
    "{vendor}\n\nInvoice Date: {date}\n\nAmount: Rs. {total}\nPayment Status: Paid",
    "Your order from {vendor}\n\nDate: {date}\nTotal Paid: ₹{total}\n\nOrder ID: {order_id}",
    "{vendor} Payment Receipt\n\n{date}\nSubtotal: ₹{subtotal}\nTaxes: ₹{tax}\nAmount Charged: ₹{total}",
    "Receipt from {vendor}\n\nTransaction Date: {date}\nBase Amount: ₹{subtotal}\nGST (18%): ₹{tax}\nFinal Amount: ₹{total}",
]

def generate_random_date():
    """Generate random date within last 90 days"""
    days_ago = random.randint(0, 90)
    date = datetime.now() - timedelta(days=days_ago)
    formats = ["%B %d, %Y", "%d/%m/%Y", "%d-%m-%Y", "%Y-%m-%d", "%d %b %Y"]
    return date.strftime(random.choice(formats)), date.strftime("%Y-%m-%d")

def generate_order_id(vendor_name):
    """Generate realistic order ID"""
    prefix = vendor_name[:3].upper()
    number = random.randint(100000, 999999)
    return f"{prefix}{number}"

def generate_receipt_example(vendor_name, vendor_info):
    """Generate a single receipt example"""
    vendor_display = random.choice([vendor_name] + vendor_info["variations"])
    subtotal = int(vendor_info["avg_amount"] * random.uniform(0.7, 1.3))
    tax = round(subtotal * 0.18, 2)
    total = subtotal + tax
    date_display, date_standard = generate_random_date()
    order_id = generate_order_id(vendor_name)

    template = random.choice(RECEIPT_TEMPLATES)
    receipt_text = template.format(
        vendor=vendor_display,
        date=date_display,
        subtotal=subtotal,
        tax=tax,
        total=total,
        order_id=order_id
    )

    return {
        "messages": [
            {
                "role": "system",
                "content": "You are a financial receipt parser specialized in Indian vendors. Extract vendor name, amount, date, and category from receipts. Return ONLY valid JSON in this exact format: {\"vendor\": \"VendorName\", \"amount\": 0.0, \"date\": \"YYYY-MM-DD\", \"category\": \"category\", \"tax\": 0.0, \"currency\": \"INR\", \"confidence\": 0.0}"
            },
            {
                "role": "user",
                "content": receipt_text
            },
            {
                "role": "assistant",
                "content": json.dumps({
                    "vendor": vendor_name,
                    "amount": float(total),
                    "date": date_standard,
                    "category": vendor_info["category"],
                    "tax": float(tax),
                    "currency": vendor_info["currency"],
                    "confidence": 0.95
                }, ensure_ascii=False)
            }
        ]
    }

def generate_dataset(examples_per_vendor=40, output_file="training_data/indian_vendors_expanded.jsonl"):
    """Generate expanded dataset with 50+ vendors"""
    Path(output_file).parent.mkdir(parents=True, exist_ok=True)

    print(f"\n{'='*60}")
    print(f"🚀 Generating EXPANDED Indian Vendor Training Data")
    print(f"{'='*60}")
    print(f"   Total Vendors: {len(INDIAN_VENDORS)}")
    print(f"   Examples per vendor: {examples_per_vendor}")
    print(f"   Expected total: {len(INDIAN_VENDORS) * examples_per_vendor}")
    print(f"{'='*60}\n")

    category_counts = {}

    with open(output_file, 'w', encoding='utf-8') as f:
        total = 0
        for vendor_name, vendor_info in INDIAN_VENDORS.items():
            category = vendor_info["category"]
            category_counts[category] = category_counts.get(category, 0) + examples_per_vendor

            for _ in range(examples_per_vendor):
                example = generate_receipt_example(vendor_name, vendor_info)
                f.write(json.dumps(example, ensure_ascii=False) + '\n')
                total += 1

            print(f"   ✅ {vendor_name:25} ({category:15}): {examples_per_vendor} examples")

    print(f"\n{'='*60}")
    print(f"📊 DATASET STATISTICS")
    print(f"{'='*60}")
    print(f"   Total examples generated: {total}")
    print(f"   Total vendors covered: {len(INDIAN_VENDORS)}")
    print(f"\n   By Category:")
    for category, count in sorted(category_counts.items()):
        print(f"      {category:15}: {count:4} examples")
    print(f"{'='*60}")
    print(f"\n✅ Dataset saved to: {output_file}")
    print(f"🎉 Ready for fine-tuning!\n")

    return total

if __name__ == "__main__":
    # Generate 40 examples per vendor = 2,000+ total examples
    generate_dataset(examples_per_vendor=40)
