"""
PRODUCTION Fine-Tuning Script - Indian Receipt Parser
- 50+ Indian vendors
- 2000+ training examples
- Full BF16 precision (no quantization)
- RTX 5090 optimized
- Ready for open-source release
"""

import sys
from pathlib import Path
sys.path.append(str(Path(__file__).parent.parent))

import torch
from transformers import (
    AutoModelForCausalLM,
    AutoTokenizer,
    TrainingArguments,
)
from peft import LoraConfig, get_peft_model
from trl import SFTTrainer
from datasets import load_dataset

# Import GPU optimizations
from config.gpu_config import configure_rtx_5090, benchmark_gpu

def main():
    """Main training function"""

    # RTX 5090 Optimizations
    configure_rtx_5090()
    benchmark_gpu()

    print("\n" + "="*60)
    print("🚀 PRODUCTION FINE-TUNING - Indian Receipt Parser")
    print("   50+ Vendors | 2000+ Examples | BF16 Precision")
    print("="*60)

    # Configuration
    MODEL_NAME = "meta-llama/Meta-Llama-3.1-8B-Instruct"
    OUTPUT_DIR = "models/indian-receipt-parser-v1"
    TRAINING_DATA_DIR = "training_data"

    # GPU Info
    print(f"\n💻 Hardware:")
    print(f"   GPU: {torch.cuda.get_device_name(0)}")
    print(f"   Compute Capability: {torch.cuda.get_device_capability()}")
    print(f"   VRAM: {torch.cuda.get_device_properties(0).total_memory / 1024**3:.1f} GB")
    print(f"   PyTorch: {torch.__version__}")
    print(f"   CUDA: {torch.version.cuda}")

    # Load dataset
    print(f"\n📚 Loading training data...")
    dataset = load_dataset(
        "json",
        data_files={
            "train": [
                f"{TRAINING_DATA_DIR}/indian_vendors_expanded.jsonl",
                f"{TRAINING_DATA_DIR}/category_classification.jsonl",
            ]
        }
    )
    print(f"   Total examples: {len(dataset['train'])}")

    # Load tokenizer
    print(f"\n🔤 Loading tokenizer...")
    tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
    tokenizer.pad_token = tokenizer.eos_token
    tokenizer.padding_side = "right"

    # Load base model in BF16 (no quantization)
    print(f"\n🤖 Loading base model in BF16 precision...")
    print(f"   Model: {MODEL_NAME}")
    print(f"   ✅ Using full BF16 precision (no quantization)")
    print(f"   ✅ Your 32GB VRAM is perfect for this!")

    model = AutoModelForCausalLM.from_pretrained(
        MODEL_NAME,
        device_map="auto",
        torch_dtype=torch.bfloat16,  # Native BF16 on RTX 5090
        trust_remote_code=True,
    )

    # Enable gradient checkpointing
    model.gradient_checkpointing_enable()
    print(f"   ✅ Gradient checkpointing enabled")

    # LoRA configuration
    print(f"\n🎯 Configuring LoRA...")
    lora_config = LoraConfig(
        r=16,                           # Rank
        lora_alpha=32,                  # Alpha scaling
        target_modules=[                # All attention layers
            "q_proj",
            "k_proj",
            "v_proj",
            "o_proj",
            "gate_proj",
            "up_proj",
            "down_proj",
        ],
        lora_dropout=0.05,
        bias="none",
        task_type="CAUSAL_LM"
    )

    model = get_peft_model(model, lora_config)
    print(f"\n📊 Trainable parameters:")
    model.print_trainable_parameters()

    # Format dataset
    def format_instruction(example):
        """Format example into Llama 3.1 chat format"""
        messages = example["messages"]
        formatted = tokenizer.apply_chat_template(
            messages,
            tokenize=False,
            add_generation_prompt=False
        )
        return {"text": formatted}

    print(f"\n📝 Formatting dataset...")
    formatted_dataset = dataset.map(
        format_instruction,
        remove_columns=dataset["train"].column_names
    )

    # Training arguments (OPTIMIZED FOR PRODUCTION)
    print(f"\n⚙️ Setting up training arguments...")
    training_args = TrainingArguments(
        output_dir=OUTPUT_DIR,
        num_train_epochs=5,              # More epochs for production
        per_device_train_batch_size=2,
        gradient_accumulation_steps=8,    # Effective batch size = 16
        learning_rate=2e-4,
        warmup_steps=100,
        logging_steps=25,
        save_steps=250,
        save_total_limit=5,
        eval_strategy="no",

        # RTX 5090 OPTIMIZATIONS
        bf16=True,                        # BF16 native on RTX 5090
        tf32=True,                        # TF32 for massive speedup
        optim="adamw_torch",              # Standard AdamW
        lr_scheduler_type="cosine",
        max_grad_norm=0.3,
        gradient_checkpointing=True,

        # Data loading optimizations
        dataloader_num_workers=4,
        dataloader_pin_memory=True,
        dataloader_persistent_workers=True,

        # Disable unnecessary features
        report_to="none",
        push_to_hub=False,
    )

    # Initialize trainer
    print(f"\n🎓 Initializing SFT Trainer...")
    trainer = SFTTrainer(
        model=model,
        train_dataset=formatted_dataset["train"],
        tokenizer=tokenizer,
        args=training_args,
        max_seq_length=512,
        dataset_text_field="text",
        packing=False,
    )

    # Train!
    print("\n" + "="*60)
    print("🚀 Starting PRODUCTION fine-tuning...")
    print("="*60)
    print(f"\nDataset Statistics:")
    print(f"  📦 Total examples: {len(dataset['train'])}")
    print(f"  🏢 Vendors covered: 50+")
    print(f"  📊 Categories: dining, groceries, shopping, transportation,")
    print(f"                entertainment, healthcare, utilities, travel")
    print(f"\nTraining Configuration:")
    print(f"  ⚙️  Precision: Full BF16 (no quantization)")
    print(f"  ⚙️  LoRA rank: 16")
    print(f"  ⚙️  Epochs: 5")
    print(f"  ⚙️  Effective batch size: 16")
    print(f"  ⚙️  Learning rate: 2e-4")
    print(f"\nHardware Optimizations:")
    print(f"  ⚡ TF32: Enabled (1.5-2x speedup)")
    print(f"  ⚡ BF16: Native RTX 5090 Tensor Cores")
    print(f"  ⚡ Gradient checkpointing: Enabled")
    print(f"  ⚡ Optimized dataloader: 4 workers")
    print("\n" + "="*60 + "\n")

    trainer.train()

    print("\n" + "="*60)
    print("✅ Training complete!")
    print("="*60)

    # Save final model
    print(f"\n💾 Saving production model...")
    model.save_pretrained(f"{OUTPUT_DIR}/final")
    tokenizer.save_pretrained(f"{OUTPUT_DIR}/final")

    print(f"\n✅ Production model saved to: {OUTPUT_DIR}/final")
    print("\n" + "="*60)
    print("🎉 PRODUCTION MODEL READY!")
    print("="*60)
    print(f"\nModel Details:")
    print(f"  📦 Name: Indian Receipt Parser v1.0")
    print(f"  🏢 Vendors: 50+ popular Indian brands")
    print(f"  📊 Categories: 8 (dining, groceries, shopping, etc.)")
    print(f"  🎯 Use Case: Receipt parsing, expense categorization")
    print(f"  📄 Format: JSON output with vendor, amount, date, category")
    print(f"\nNext Steps:")
    print(f"  1. Test model: python test_interactive.py")
    print(f"  2. Create model card for Hugging Face")
    print(f"  3. Package for distribution")
    print("\n🌟 Ready to help India manage expenses better! 🇮🇳\n")


if __name__ == "__main__":
    main()
