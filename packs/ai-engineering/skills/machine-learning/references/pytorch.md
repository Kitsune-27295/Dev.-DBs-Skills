# PyTorch pitfalls

Behaviour as of the PyTorch 2.x line; check current docs for the installed version. The seed function and several points below ran on 2.16.0 (CPU only).

## Loop

- `model.train()` for training; `model.eval()` plus `torch.no_grad()` or `inference_mode()` for evaluation. `no_grad` alone leaves dropout and batch-norm in training behaviour.
- Average losses by sample: add `loss.item() * batch_size` and divide by samples seen, not by number of batches.
- Gradient accumulation: divide the loss by the accumulation steps and handle the final partial group.
- Mixed precision with float16 uses a `GradScaler`: `scale(loss).backward()`, `unscale_(opt)` before clipping, `step`, `update`. bfloat16 normally needs no scaler. Gate autocast on the device actually used.
- Step the scheduler after the optimizer, at the unit (step or epoch) it was configured for.
- Keeping `loss` tensors in a list keeps their graphs and grows memory; store `.item()` or `.detach()`.
- Output shape `(N,1)` against target `(N,)` broadcasts to `(N,N)`: MSE, L1 and Huber losses only warn (BCE raises), a hand-written `pred - y` is silent.
- `CrossEntropyLoss` takes raw logits; do not apply softmax first.

## Reproducibility

```python
import os, random, numpy as np, torch

def seed_all(seed: int) -> torch.Generator:
    os.environ["CUBLAS_WORKSPACE_CONFIG"] = ":4096:8"  # set before CUDA starts
    random.seed(seed); np.random.seed(seed); torch.manual_seed(seed)
    torch.use_deterministic_algorithms(True)
    torch.backends.cudnn.benchmark = False
    return torch.Generator().manual_seed(seed)  # pass to DataLoader(generator=...)
```

Seed flags alone are not enough: some ops are nondeterministic (the call above makes them raise), data-loader workers need their own seeding for extra libraries (`worker_init_fn`), and results can differ across versions, hardware and device counts. Deterministic mode is slower. With distributed training call `sampler.set_epoch(epoch)`.

## Data loading

`num_workers`, `pin_memory` and `persistent_workers` help only if loading is the bottleneck: profile first. `drop_last=True` is for training, never evaluation. On Windows and macOS, guard the entry point with `if __name__ == "__main__":` when using workers. Sort file lists from `glob` for a stable order.

## Checkpoints

Save model, optimizer, scheduler, scaler, epoch and step, RNG states and config; a weights-only file cannot resume. Load with `map_location="cpu"` and keep `weights_only=True` (the default since 2.6); never disable it for untrusted files. A compiled model's state keys carry an `_orig_mod.` prefix: save the original module. Write to a temporary file then rename.

## Memory and speed

Out of memory: smaller batch, mixed precision, accumulation, then activation checkpointing (`checkpoint(block, x, use_reentrant=False)`). `torch.compile` recompiles on changing shapes; pad or bucket, and measure. Use `torch.profiler` before optimising. In-place ops can break autograd when the original value is needed for the gradient.
