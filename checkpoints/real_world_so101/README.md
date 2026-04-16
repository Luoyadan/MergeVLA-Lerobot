# Real-world SO-101 checkpoints (PyTorch)

This directory stores **raw training checkpoints** (`.pt`) from MergeVLA experiments on the physical SO-101 arm. They are **not** in the Hugging Face LeRobot layout (`config.json` + `model.safetensors`) that `policy.from_pretrained()` expects out of the box.

| File | Training step (filename) | Size (approx.) | Notes |
|------|--------------------------|----------------|--------|
| `ckpt_1426.pt` | 1426 | ~11 MB | Verify task mapping against your experiment log |
| `ckpt_2076.pt` | 2076 | ~11 MB | Same as above |
| `ckpt_2701.pt` | 2701 | ~11 MB | Same as above |

The MergeVLA project page reports three real-world skills (pick, push, stack). This repository ships **three** checkpoints; align each file with the correct skill using your training configuration or metrics before deployment.

For running inference with LeRobot’s standard CLI, export or convert weights to a **pretrained model directory** (see [docs/CHECKPOINTS.md](../../docs/CHECKPOINTS.md)).
