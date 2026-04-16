# Changelog

All notable changes to this **distribution repository** (layout, docs) are recorded here. For the LeRobot library itself, see the history inside **`source_code/`**.

## [0.3.0] — 2026-04-16

### Removed

- Root **`checkpoints/`** tree and **`docs/CHECKPOINTS.md`** — previously described / bundled weight material that did not match this MergeVLA + Prismatic stack. **Weights are BYO** (local export or Hugging Face).

### Changed

- README and deployment doc now describe the expected **`--policy.path`** bundle only; Changelog badge **0.3.0**.

## [0.2.0] — 2026-04-16

### Changed

- **Removed** the duplicate `lerobot/` subtree; **canonical code** now lives in **`source_code/`** (synced from the lab LeRobot fork, excluding multi-GB weight folders).
- Renamed policy package **`policies/adapter` → `policies/mergevla`**; registered config type **`mergevla`** with legacy alias **`adapter`** for existing configs.
- Added optional extra **`mergevla`** in `source_code/pyproject.toml` (transformers + PEFT + scipy + qwen-vl-utils).

## [0.1.0] — 2026-04-16

### Added

- Documentation: root `README.md`, `docs/REAL_WORLD_DEPLOYMENT.md`
- Root `.gitignore` for Python / ML artifacts

### Removed (in 0.3.0)

- An earlier **`checkpoints/`** experiment was retracted; do not rely on it for MergeVLA SO-101 runs.
