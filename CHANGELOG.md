# Changelog

All notable changes to this **distribution repository** (layout, docs, packaged checkpoints) are recorded here. For upstream LeRobot library changes, see the history inside `lerobot/`.

## [0.2.0] — 2026-04-16

### Changed

- **Removed** the duplicate `lerobot/` subtree; **canonical code** now lives in **`source_code/`** (synced from the lab LeRobot fork, excluding multi-GB weight folders).
- Renamed policy package **`policies/adapter` → `policies/mergevla`**; registered config type **`mergevla`** with legacy alias **`adapter`** for existing checkpoints.
- Added optional extra **`mergevla`** in `source_code/pyproject.toml` (transformers + PEFT + scipy + qwen-vl-utils).

## [0.1.0] — 2026-04-16

### Added

- `checkpoints/real_world_so101/` with three PyTorch checkpoints (`ckpt_1426.pt`, `ckpt_2076.pt`, `ckpt_2701.pt`)
- Documentation: root `README.md`, `docs/CHECKPOINTS.md`, `docs/REAL_WORLD_DEPLOYMENT.md`
- Root `.gitignore` for Python / ML artifacts

### Notes

- Prefer Hugging Face model repos for public release of `config.json` + `model.safetensors` (see docs)
