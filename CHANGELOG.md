# Changelog

All notable changes to this **distribution repository** (layout, docs, packaged checkpoints) are recorded here. For upstream LeRobot library changes, see the history inside `lerobot/`.

## [0.1.0] — 2026-04-16

### Added

- Initial public layout: `lerobot/` fork snapshot for MergeVLA / SO-101 deployment
- `checkpoints/real_world_so101/` with three PyTorch checkpoints (`ckpt_1426.pt`, `ckpt_2076.pt`, `ckpt_2701.pt`)
- Documentation: root `README.md`, `docs/CHECKPOINTS.md`, `docs/REAL_WORLD_DEPLOYMENT.md`
- Root `.gitignore` for Python / ML artifacts

### Notes

- Map each checkpoint to pick / push / stack (or other skills) using your own experiment metadata before deployment
- Prefer Hugging Face model repos for public release of `config.json` + `model.safetensors` (see docs)
