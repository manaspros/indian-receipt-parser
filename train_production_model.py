"""
ONE-COMMAND Production Training
Generates expanded dataset and trains production model
"""

import subprocess
import sys
from pathlib import Path

def run_command(description, command):
    """Run a command and handle errors"""
    print("\n" + "="*60)
    print(f"🚀 {description}")
    print("="*60 + "\n")

    result = subprocess.run(command, shell=True)

    if result.returncode != 0:
        print(f"\n❌ Error: {description} failed!")
        print(f"   Command: {command}")
        sys.exit(1)

    print(f"\n✅ {description} completed successfully!")
    return True

def main():
    print("\n" + "="*60)
    print("🎯 INDIAN RECEIPT PARSER - PRODUCTION TRAINING")
    print("="*60)
    print("\nThis will:")
    print("1. Generate 2000+ training examples (50+ vendors)")
    print("2. Fine-tune Llama 3.1 8B with LoRA (Full BF16)")
    print("3. Create production-ready model")
    print("\nVendors covered:")
    print("  🍕 Food: Zomato, Swiggy, Dominos, McDonald's, KFC, +more")
    print("  🛒 Groceries: BigBasket, Blinkit, Zepto, Instamart, +more")
    print("  🛍️  Shopping: Amazon, Flipkart, Myntra, Meesho, Ajio, +more")
    print("  🚗 Transport: Ola, Uber, Rapido, Namma Yatri, BluSmart")
    print("  💊 Healthcare: Apollo, 1mg, PharmEasy, Netmeds, +more")
    print("  🎬 Entertainment: BookMyShow, Netflix, Hotstar, +more")
    print("  💳 FinTech: Paytm, PhonePe, GooglePay, +more")
    print("  ✈️  Travel: MakeMyTrip, Goibibo, IRCTC, OYO")
    print("\nEstimated time: 60-90 minutes on RTX 5090")
    print("VRAM usage: ~18-20 GB (BF16 precision)")

    response = input("\nContinue? (y/n): ")
    if response.lower() != 'y':
        print("Training cancelled.")
        sys.exit(0)

    # Step 1: Generate expanded dataset
    run_command(
        "Generating expanded dataset (50+ vendors, 2000+ examples)",
        f"{sys.executable} scripts/generate_expanded_vendors.py"
    )

    # Step 2: Generate category classification data
    run_command(
        "Generating category classification data",
        f"{sys.executable} scripts/generate_categories.py"
    )

    # Step 3: Fine-tune production model
    run_command(
        "Fine-tuning production model (5 epochs, ~60-90 min)",
        f"{sys.executable} scripts/finetune_production.py"
    )

    print("\n" + "="*60)
    print("🎉 PRODUCTION MODEL COMPLETE!")
    print("="*60)
    print("\n✅ Your fine-tuned model is ready!")
    print(f"📁 Location: models/indian-receipt-parser-v1/final")
    print("\nModel covers 50+ Indian vendors:")
    print("  - Zomato, Swiggy, BigBasket, Blinkit, Amazon, Flipkart")
    print("  - Ola, Uber, Paytm, PhonePe, Apollo, BookMyShow")
    print("  - And 40+ more popular Indian brands!")
    print("\nNext steps:")
    print("  1. Test: python test_interactive.py")
    print("  2. Create model card for Hugging Face")
    print("  3. Share with the community!")
    print("\n🌟 Ready to help India with expense tracking! 🇮🇳")

if __name__ == "__main__":
    main()
