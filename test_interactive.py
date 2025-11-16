"""
Interactive Model Testing - Test your fine-tuned model with custom receipts
"""

import torch
from transformers import AutoTokenizer, AutoModelForCausalLM
from peft import PeftModel
import json

print("\n" + "="*60)
print("🧪 INTERACTIVE MODEL TESTING")
print("="*60)

print("\n🔄 Loading fine-tuned model...")
tokenizer = AutoTokenizer.from_pretrained("meta-llama/Meta-Llama-3.1-8B-Instruct")
base_model = AutoModelForCausalLM.from_pretrained(
    "meta-llama/Meta-Llama-3.1-8B-Instruct",
    device_map="auto",
    torch_dtype=torch.bfloat16
)
model = PeftModel.from_pretrained(base_model, "models/lumen-receipt-lora/final")
print("✅ Model loaded successfully!")

# Test receipts
test_receipts = {
    "1": "Thank you for ordering from Zomato\n\nOrder Date: 14/11/2024\n\nSubtotal: ₹450\nTax: ₹81\nTotal: ₹531",
    "2": "Swiggy Receipt\n\nDate: Nov 14, 2024\nAmount Paid: ₹680\n\nThank you!",
    "3": "BigBasket Order\n\nDate: 15-11-2024\nAmount: Rs. 1850",
    "4": "Flipkart Invoice\n\n12/11/2024\n\nTotal: ₹1299",
    "5": "BookMyShow\nMovie Ticket\nDate: 16 Nov 2024\nAmount: ₹400",
    "6": "Ola Cabs\nRide on 14/11/2024\nFare: ₹150",
    "custom": "Enter your own receipt text"
}

def test_receipt(receipt_text):
    """Test a single receipt"""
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

def main():
    """Interactive testing loop"""

    while True:
        print("\n" + "="*60)
        print("📄 TEST RECEIPTS:")
        print("="*60)
        print("\n[1] Zomato receipt (₹531)")
        print("[2] Swiggy receipt (₹680)")
        print("[3] BigBasket order (₹1850)")
        print("[4] Flipkart invoice (₹1299)")
        print("[5] BookMyShow ticket (₹400)")
        print("[6] Ola ride (₹150)")
        print("[7] Custom receipt (enter your own)")
        print("[0] Exit")

        choice = input("\nSelect test (0-7): ").strip()

        if choice == "0":
            print("\n👋 Exiting. Happy testing!")
            break

        if choice == "7":
            print("\n📝 Enter your receipt text (press Enter twice when done):")
            lines = []
            while True:
                line = input()
                if line == "" and lines:
                    break
                lines.append(line)
            receipt_text = "\n".join(lines)
        elif choice in test_receipts:
            receipt_text = test_receipts[choice]
        else:
            print("❌ Invalid choice. Please select 0-7.")
            continue

        print("\n" + "-"*60)
        print("📄 RECEIPT:")
        print("-"*60)
        print(receipt_text)

        print("\n🤖 PROCESSING...")
        result = test_receipt(receipt_text)

        print("\n" + "-"*60)
        print("📊 MODEL OUTPUT:")
        print("-"*60)
        print(result)

        # Try to parse as JSON and pretty print
        try:
            parsed = json.loads(result)
            print("\n✅ PARSED JSON:")
            print(json.dumps(parsed, indent=2, ensure_ascii=False))

            print("\n📋 EXTRACTED INFORMATION:")
            print(f"   Vendor:   {parsed.get('vendor', 'N/A')}")
            print(f"   Amount:   ₹{parsed.get('amount', 'N/A')}")
            print(f"   Date:     {parsed.get('date', 'N/A')}")
            print(f"   Category: {parsed.get('category', 'N/A')}")
            if 'tax' in parsed:
                print(f"   Tax:      ₹{parsed.get('tax', 'N/A')}")
            if 'confidence' in parsed:
                print(f"   Confidence: {parsed.get('confidence', 'N/A')}")
        except json.JSONDecodeError:
            print("\n⚠️ Output is not valid JSON (model may need more training)")

        print("\n" + "="*60)

if __name__ == "__main__":
    print("\n✅ Ready to test! The model has been fine-tuned on:")
    print("   - Zomato, Swiggy, BigBasket, Flipkart, Amazon India")
    print("   - Myntra, BookMyShow, Ola, Uber, Blinkit, Zepto")
    print("   - Paytm, Apollo Pharmacy")
    print("\nLet's see how well it recognizes them!\n")

    main()
