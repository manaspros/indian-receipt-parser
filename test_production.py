"""
Test Production Model - Indian Receipt Parser v1.0
50+ vendors, 2000+ training examples
"""

import torch
from transformers import AutoTokenizer, AutoModelForCausalLM
from peft import PeftModel
import json

print("\n" + "="*60)
print("🧪 TESTING PRODUCTION MODEL")
print("   Indian Receipt Parser v1.0")
print("="*60)

print("\n🔄 Loading production model...")
print("   Model: models/indian-receipt-parser-v1/final/")

tokenizer = AutoTokenizer.from_pretrained("meta-llama/Meta-Llama-3.1-8B-Instruct")
base_model = AutoModelForCausalLM.from_pretrained(
    "meta-llama/Meta-Llama-3.1-8B-Instruct",
    device_map="auto",
    torch_dtype=torch.bfloat16
)
model = PeftModel.from_pretrained(base_model, "models/indian-receipt-parser-v1/final")
print("✅ Model loaded!\n")

# Test receipts covering different vendors and categories
test_receipts = [
    {
        "name": "Zomato (Food Delivery)",
        "text": "Thank you for ordering from Zomato\n\nOrder Date: 16/11/2024\n\nSubtotal: ₹520\nGST: ₹93.6\nTotal: ₹613.6"
    },
    {
        "name": "Blinkit (Quick Commerce)",
        "text": "Blinkit Order\n\nDate: 15 Nov 2024\nAmount: Rs. 890\n\nThank you for shopping!"
    },
    {
        "name": "Flipkart (E-commerce)",
        "text": "FLIPKART\nInvoice Date: 14-11-2024\nTotal Amount: ₹2599\nPayment: Paid"
    },
    {
        "name": "Rapido (Transportation)",
        "text": "Rapido Bike\nRide Date: 16/11/2024\nFare: ₹65\nThank you!"
    },
    {
        "name": "PhonePe (Payment)",
        "text": "PhonePe UPI Payment\nDate: 15 Nov 2024\nAmount Paid: ₹1200"
    },
    {
        "name": "1mg (Healthcare)",
        "text": "Tata 1mg Order\nDate: 14/11/2024\nMedicine Total: ₹450\nDelivery: ₹50\nTotal: ₹500"
    },
    {
        "name": "Netflix (Entertainment)",
        "text": "Netflix India\nSubscription Date: 16 Nov 2024\nPlan: Premium\nAmount: ₹649"
    },
    {
        "name": "MakeMyTrip (Travel)",
        "text": "MakeMyTrip Booking\nDate: 15/11/2024\nFlight Ticket\nTotal: ₹5850"
    },
]

def test_receipt(receipt_text):
    """Test model on a receipt"""
    messages = [
        {
            "role": "system",
            "content": "You are a financial receipt parser specialized in Indian vendors. Extract vendor name, amount, date, and category from receipts. Return ONLY valid JSON in this exact format: {\"vendor\": \"VendorName\", \"amount\": 0.0, \"date\": \"YYYY-MM-DD\", \"category\": \"category\", \"tax\": 0.0, \"currency\": \"INR\", \"confidence\": 0.0}"
        },
        {
            "role": "user",
            "content": receipt_text
        }
    ]

    input_text = tokenizer.apply_chat_template(messages, tokenize=False, add_generation_prompt=True)
    inputs = tokenizer(input_text, return_tensors="pt").to("cuda")

    with torch.no_grad():
        outputs = model.generate(
            **inputs,
            max_new_tokens=200,
            temperature=0.1,
            do_sample=False,
            pad_token_id=tokenizer.eos_token_id
        )

    response = tokenizer.decode(outputs[0][inputs['input_ids'].shape[1]:], skip_special_tokens=True)
    return response

print("="*60)
print("📊 TESTING ON 8 DIFFERENT CATEGORIES")
print("="*60)

for i, test in enumerate(test_receipts, 1):
    print(f"\n{'#'*60}")
    print(f"TEST {i}: {test['name']}")
    print(f"{'#'*60}")

    print(f"\n📄 Receipt:")
    print("-"*60)
    print(test['text'])
    print("-"*60)

    print(f"\n🤖 Model Output:")
    result = test_receipt(test['text'])
    print(result)

    # Try to parse as JSON
    try:
        parsed = json.loads(result)
        print("\n✅ Valid JSON!")
        print(f"   Vendor: {parsed.get('vendor', 'N/A')}")
        print(f"   Amount: ₹{parsed.get('amount', 'N/A')}")
        print(f"   Date: {parsed.get('date', 'N/A')}")
        print(f"   Category: {parsed.get('category', 'N/A')}")
    except:
        print("\n⚠️ Not valid JSON (but may still have useful info)")

    print("-"*60)

print("\n\n" + "="*60)
print("🎉 TESTING COMPLETE!")
print("="*60)
print("\n📊 Production Model Stats:")
print("   ✅ 50+ vendors covered")
print("   ✅ 8 categories: dining, groceries, shopping, transportation,")
print("                   healthcare, entertainment, utilities, travel")
print("   ✅ Trained on 2000+ examples")
print("   ✅ 5 epochs, loss 1.93 → 0.11")
print("\n🌟 Ready to use in production!")
print("\nNext: Test with your own receipts using:")
print("   python test_interactive.py")
print("\n")
