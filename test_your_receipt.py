"""
Test YOUR OWN Receipt - Production Model
Enter any Indian vendor receipt and get instant results!
"""

import torch
from transformers import AutoTokenizer, AutoModelForCausalLM
from peft import PeftModel
import json

print("\n" + "="*60)
print("📝 TEST YOUR OWN RECEIPT")
print("   Indian Receipt Parser v1.0 (Production)")
print("="*60)

print("\n🔄 Loading model...")
tokenizer = AutoTokenizer.from_pretrained("meta-llama/Meta-Llama-3.1-8B-Instruct")
base_model = AutoModelForCausalLM.from_pretrained(
    "meta-llama/Meta-Llama-3.1-8B-Instruct",
    device_map="auto",
    torch_dtype=torch.bfloat16
)
model = PeftModel.from_pretrained(base_model, "models/indian-receipt-parser-v1/final")
print("✅ Model ready!\n")

def test_receipt(receipt_text):
    """Test model on receipt"""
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
print("📄 ENTER YOUR RECEIPT TEXT")
print("="*60)
print("\nSupported vendors (50+):")
print("  🍕 Food: Zomato, Swiggy, Dominos, McDonald's, KFC...")
print("  🛒 Groceries: BigBasket, Blinkit, Zepto, Instamart...")
print("  🛍️  Shopping: Amazon, Flipkart, Myntra, Meesho, Ajio...")
print("  🚗 Transport: Ola, Uber, Rapido, Namma Yatri...")
print("  💊 Healthcare: Apollo, 1mg, PharmEasy, Netmeds...")
print("  🎬 Entertainment: BookMyShow, Netflix, Hotstar...")
print("  💳 FinTech: Paytm, PhonePe, GooglePay, CRED...")
print("  ✈️  Travel: MakeMyTrip, Goibibo, IRCTC, OYO...")

while True:
    print("\n" + "="*60)
    print("Enter your receipt text below.")
    print("(Type 'quit' to exit, or press Enter twice when done)")
    print("="*60 + "\n")

    lines = []
    empty_count = 0

    while True:
        line = input()
        if line.lower() == 'quit':
            print("\n👋 Goodbye!")
            exit()
        if line == "":
            empty_count += 1
            if empty_count >= 2:
                break
        else:
            empty_count = 0
            lines.append(line)

    if not lines:
        print("❌ No text entered. Try again!")
        continue

    receipt_text = "\n".join(lines)

    print("\n" + "-"*60)
    print("📄 YOUR RECEIPT:")
    print("-"*60)
    print(receipt_text)
    print("-"*60)

    print("\n🤖 PROCESSING...")
    result = test_receipt(receipt_text)

    print("\n" + "-"*60)
    print("📊 MODEL OUTPUT:")
    print("-"*60)
    print(result)
    print("-"*60)

    # Try to parse as JSON
    try:
        parsed = json.loads(result)
        print("\n✅ PARSED RESULT:")
        print(f"   Vendor:    {parsed.get('vendor', 'N/A')}")
        print(f"   Amount:    ₹{parsed.get('amount', 'N/A')}")
        print(f"   Date:      {parsed.get('date', 'N/A')}")
        print(f"   Category:  {parsed.get('category', 'N/A')}")
        if 'tax' in parsed:
            print(f"   Tax:       ₹{parsed.get('tax', 'N/A')}")
        if 'confidence' in parsed:
            print(f"   Confidence: {parsed.get('confidence', 'N/A')}")
    except:
        print("\n⚠️ Could not parse as JSON, but extraction may still be useful")

    print("\n" + "="*60)
    print("Test another receipt? (Just start typing, or type 'quit')")
