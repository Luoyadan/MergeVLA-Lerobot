# MergeVLA LeRobot source

This directory is the **installable LeRobot tree** for the MergeVLA real-robot stack.

- **Policy:** `src/lerobot/policies/mergevla/` — registered as **`mergevla`** (and legacy **`adapter`** for old `config.json` files).
- **Install:** from this folder, `pip install -e ".[mergevla,feetech]"` (see root `README.md`).

Large weight directories (`pretrained_models/`, `checkpoints*/`) are excluded from git via the root `.gitignore`; download bases and task checkpoints separately or from the Hugging Face Hub.
