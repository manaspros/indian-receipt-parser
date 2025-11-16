"""RTX 5090 Compute Capability 12.0 Optimizations"""
import torch

def configure_rtx_5090():
    """Apply all RTX 5090 optimizations"""

    # Enable TensorFloat-32 (1.5-2x speedup)
    torch.backends.cuda.matmul.allow_tf32 = True
    torch.backends.cudnn.allow_tf32 = True

    # Enable cuDNN benchmarking (20-40% speedup for fixed input sizes)
    torch.backends.cudnn.benchmark = True

    # Set optimal memory allocation strategy
    torch.cuda.empty_cache()

    print("✅ RTX 5090 optimizations enabled:")
    print(f"   - TF32: {torch.backends.cuda.matmul.allow_tf32}")
    print(f"   - cuDNN Benchmark: {torch.backends.cudnn.benchmark}")
    print(f"   - Compute Capability: {torch.cuda.get_device_capability()}")
    print(f"   - GPU Memory: {torch.cuda.get_device_properties(0).total_memory / 1024**3:.1f} GB")

    return True

def benchmark_gpu():
    """Quick GPU performance test"""
    import time

    print("\n🧪 Running GPU benchmark...")
    a = torch.randn(12000, 12000, device="cuda", dtype=torch.float16)
    b = torch.randn(12000, 12000, device="cuda", dtype=torch.float16)

    torch.cuda.synchronize()
    t0 = time.time()
    c = a @ b
    torch.cuda.synchronize()
    elapsed = time.time() - t0

    print(f"   Matrix multiplication (12000x12000): {elapsed:.3f}s")
    print(f"   Expected: 0.1-0.3s (5090 should be ~0.15s)")

    if elapsed < 0.5:
        print("   ✅ GPU performance: EXCELLENT")
    else:
        print("   ⚠️ GPU performance: SLOW (check drivers)")

    return elapsed
