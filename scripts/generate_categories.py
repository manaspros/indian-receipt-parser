"""Generate category classification training data"""
import json
import random
from pathlib import Path

CATEGORIES = {
    "dining": {
        "vendors": ["Zomato", "Swiggy", "McDonald's", "KFC", "Dominos"],
        "items": ["Biryani", "Pizza", "Burger", "Coffee"],
    },
    "groceries": {
        "vendors": ["BigBasket", "Blinkit", "Zepto", "DMart"],
        "items": ["Rice", "Dal", "Milk", "Vegetables"],
    },
    "shopping": {
        "vendors": ["Amazon", "Flipkart", "Myntra", "Meesho"],
        "items": ["Shirt", "Shoes", "Mobile", "Laptop"],
    },
    "entertainment": {
        "vendors": ["BookMyShow", "Netflix", "Prime Video"],
        "items": ["Movie Ticket", "Subscription"],
    },
    "transportation": {
        "vendors": ["Ola", "Uber", "Rapido"],
        "items": ["Ride", "Fuel"],
    },
    "healthcare": {
        "vendors": ["Apollo Pharmacy", "1mg"],
        "items": ["Medicine", "Consultation"],
    },
    "utilities": {
        "vendors": ["Paytm", "PhonePe", "Jio"],
        "items": ["Bill Payment", "Recharge"],
    },
    "travel": {
        "vendors": ["MakeMyTrip", "IRCTC", "OYO"],
        "items": ["Flight", "Hotel"],
    }
}

def generate_category_example(category, category_info):
    vendor = random.choice(category_info["vendors"])
    amount = random.randint(100, 5000)
    user_content = f"Vendor: {vendor}, Amount: ₹{amount}"

    return {
        "messages": [
            {
                "role": "system",
                "content": "You are an expense categorizer. Categorize expenses into: dining, groceries, shopping, entertainment, transportation, healthcare, utilities, travel. Return JSON: {\"category\": \"category_name\", \"confidence\": 0.0}"
            },
            {
                "role": "user",
                "content": user_content
            },
            {
                "role": "assistant",
                "content": json.dumps({
                    "category": category,
                    "confidence": round(random.uniform(0.92, 0.99), 2)
                })
            }
        ]
    }

def generate_dataset(examples_per_category=30, output_file="training_data/category_classification.jsonl"):
    Path(output_file).parent.mkdir(parents=True, exist_ok=True)

    print(f"🚀 Generating category classification data...")

    with open(output_file, 'w', encoding='utf-8') as f:
        total = 0
        for category, category_info in CATEGORIES.items():
            for _ in range(examples_per_category):
                example = generate_category_example(category, category_info)
                f.write(json.dumps(example, ensure_ascii=False) + '\n')
                total += 1
            print(f"   ✅ {category}: {examples_per_category} examples")

    print(f"\n✅ Generated {total} examples → {output_file}")
    return total

if __name__ == "__main__":
    generate_dataset(examples_per_category=30)
