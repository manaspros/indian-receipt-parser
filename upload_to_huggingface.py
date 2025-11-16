"""
Upload Model to Hugging Face Hub
Uploads LoRA adapters (small ~100MB) - NOT the full base model
"""

from huggingface_hub import HfApi, create_repo, upload_folder
import os
from pathlib import Path

print("\n" + "="*60)
print("🤗 UPLOAD TO HUGGING FACE HUB")
print("="*60)

# Configuration
MODEL_PATH = "models/indian-receipt-parser-v1/final"
REPO_NAME = "indian-receipt-parser-v1"  # Change this to your preference
USERNAME = None  # Will be auto-detected from login

print("\n📋 PRE-UPLOAD CHECKLIST:")
print("-"*60)

# Check 1: Model exists
if not Path(MODEL_PATH).exists():
    print("❌ Model not found at:", MODEL_PATH)
    print("   Please train the model first:")
    print("   python train_production_model.py")
    exit(1)
else:
    print(f"✅ Model found: {MODEL_PATH}")

# Check 2: Model files
adapter_model = Path(MODEL_PATH) / "adapter_model.safetensors"
adapter_config = Path(MODEL_PATH) / "adapter_config.json"

if adapter_model.exists() and adapter_config.exists():
    size_mb = adapter_model.stat().st_size / (1024*1024)
    print(f"✅ LoRA adapters ready (~{size_mb:.1f} MB)")
else:
    print("❌ Missing adapter files")
    exit(1)

# Check 3: Hugging Face login
print("\n🔐 Checking Hugging Face authentication...")
api = HfApi()

try:
    user_info = api.whoami()
    USERNAME = user_info['name']
    print(f"✅ Logged in as: {USERNAME}")
except:
    print("❌ Not logged in to Hugging Face")
    print("\nPlease login first:")
    print("   huggingface-cli login")
    print("\nOr login with token:")
    token = input("\nEnter your HF token (or 'quit' to exit): ")
    if token.lower() == 'quit':
        exit(0)
    try:
        api = HfApi(token=token)
        user_info = api.whoami(token=token)
        USERNAME = user_info['name']
        print(f"✅ Logged in as: {USERNAME}")
    except:
        print("❌ Login failed. Please check your token.")
        exit(1)

# Repository name
full_repo_name = f"{USERNAME}/{REPO_NAME}"

print("\n" + "="*60)
print("📦 UPLOAD CONFIGURATION")
print("="*60)
print(f"\nRepository: {full_repo_name}")
print(f"Model Path: {MODEL_PATH}")
print(f"File Size: ~{size_mb:.1f} MB (LoRA adapters only)")
print(f"\nWhat will be uploaded:")
print("  ✅ adapter_model.safetensors (LoRA weights)")
print("  ✅ adapter_config.json (LoRA config)")
print("  ✅ tokenizer files")
print("  ✅ special_tokens_map.json")
print("\nWhat will NOT be uploaded:")
print("  ❌ Base Llama model (~16GB) - users will download separately")

response = input("\nContinue with upload? (y/n): ")
if response.lower() != 'y':
    print("Upload cancelled.")
    exit(0)

print("\n" + "="*60)
print("🚀 STARTING UPLOAD")
print("="*60)

try:
    # Step 1: Create repository
    print("\n[1/3] Creating repository...")
    try:
        repo_url = create_repo(
            repo_id=full_repo_name,
            repo_type="model",
            exist_ok=True,
            private=False  # Set to True for private repo
        )
        print(f"✅ Repository created/exists: {repo_url}")
    except Exception as e:
        print(f"⚠️ Repository might already exist: {e}")
        repo_url = f"https://huggingface.co/{full_repo_name}"

    # Step 2: Upload model files
    print("\n[2/3] Uploading model files...")
    print("   This may take a few minutes...")

    upload_folder(
        folder_path=MODEL_PATH,
        repo_id=full_repo_name,
        repo_type="model",
        commit_message="Upload Indian Receipt Parser v1.0 - LoRA adapters"
    )
    print("✅ Model files uploaded!")

    # Step 3: Upload model card
    print("\n[3/3] Uploading model card...")
    model_card_path = Path("MODEL_CARD.md")

    if model_card_path.exists():
        api.upload_file(
            path_or_fileobj=str(model_card_path),
            path_in_repo="README.md",
            repo_id=full_repo_name,
            repo_type="model",
        )
        print("✅ Model card uploaded!")
    else:
        print("⚠️ MODEL_CARD.md not found, skipping...")

    print("\n" + "="*60)
    print("🎉 UPLOAD COMPLETE!")
    print("="*60)
    print(f"\n✅ Your model is now public at:")
    print(f"   {repo_url}")
    print(f"\n📖 View your model:")
    print(f"   https://huggingface.co/{full_repo_name}")
    print(f"\n💾 Download command for others:")
    print(f"   huggingface-cli download {full_repo_name}")
    print(f"\n🐍 Use in code:")
    print(f'''
from peft import PeftModel
from transformers import AutoModelForCausalLM

base_model = AutoModelForCausalLM.from_pretrained(
    "meta-llama/Meta-Llama-3.1-8B-Instruct",
    device_map="auto",
    torch_dtype=torch.bfloat16
)
model = PeftModel.from_pretrained(base_model, "{full_repo_name}")
''')

    print("\n📣 Next steps:")
    print("   1. Edit model card on Hugging Face website")
    print("   2. Add tags: india, receipt-parsing, llm, fintech")
    print("   3. Share on Twitter/LinkedIn!")
    print("   4. Add to Hugging Face spaces for demo")

except Exception as e:
    print(f"\n❌ Upload failed: {e}")
    print("\nTroubleshooting:")
    print("   - Check internet connection")
    print("   - Verify HF token has write permissions")
    print("   - Try: huggingface-cli login")
    exit(1)

print("\n")
