"""Test the fine-tuned model"""
import torch
from transformers import AutoTokenizer, AutoModelForCausalLM
from peft import PeftModel

print("🔄 Loading model...")
tokenizer = AutoTokenizer.from_pretrained("meta-llama/Meta-Llama-3.1-8B-Instruct")
base_model = AutoModelForCausalLM.from_pretrained(
    "meta-llama/Meta-Llama-3.1-8B-Instruct",
    device_map="auto",
    torch_dtype=torch.bfloat16
)
model = PeftModel.from_pretrained(base_model, "models/lumen-receipt-lora/final")

test_receipts = [
    "Thank you for ordering from Zomato\n\nOrder Date: 14/11/2024\n\nTotal: ₹531",
    "Swiggy Receipt\nDate: Nov 14, 2024\nAmount: ₹680",
    "BigBasket Order\nAmount: Rs. 1850",
]

print("\n" + "="*60)
print("🧪 Testing Fine-Tuned Model")
print("="*60)

for i, receipt in enumerate(test_receipts, 1):
    messages = [
        {"role": "system", "content": "You are a receipt parser. Return JSON."},
        {"role": "user", "content": receipt}
    ]

    input_text = tokenizer.apply_chat_template(messages, tokenize=False, add_generation_prompt=True)
    inputs = tokenizer(input_text, return_tensors="pt").to("cuda")

    outputs = model.generate(**inputs, max_new_tokens=200, temperature=0.1, do_sample=False)
    response = tokenizer.decode(outputs[0][inputs['input_ids'].shape[1]:], skip_special_tokens=True)

    print(f"\n📄 Test {i}: {receipt[:40]}...")
    print(f"Output: {response}")
    print("-" * 60)
