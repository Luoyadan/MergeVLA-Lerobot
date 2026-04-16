# Checkpoints and weight formats

## Two formats you may encounter

1. **LeRobot / Hugging Face policy folder** (recommended for `lerobot-record`, `lerobot-eval`, and `MergeVLAPolicy.from_pretrained`):
   - `config.json` — policy configuration (`"type": "mergevla"` or legacy `"adapter"`)
   - `model.safetensors` — backbone weights (or split shards on the Hub)
   - Often a **`lora_adapter/`** subtree with `adapter_model.safetensors` when using PEFT (see your training export)

2. **Raw PyTorch checkpoint** (`.pt` in `checkpoints/real_world_so101/`):
   - Typically produced by custom training loops
   - May contain `state_dict`, optimizer state, step counters, or nested dictionaries
   - Must be converted or loaded with project-specific code before use with the stock LeRobot CLI

## Should you publish on Hugging Face?

**Yes, if you want others to reproduce real-robot results** — with these benefits:

- **Versioning**: tags and revisions per paper release
- **Large files**: Git LFS on the Hub without bloating this Git repo
- **Ergonomics**: `huggingface-cli download USER/MergeVLA-SO101-PickCube --local-dir ./policy_pick`
- **Model cards**: task strings, camera setup, calibration notes, and safety disclaimers live next to the weights

**When Git-only is enough**

- Internal lab use only
- Checkpoints stay small (tens of MB) and you accept binary churn in git history

**Recommendation for this project**

- Keep **source code** here; publish **deployment-ready** folders (config + safetensors) on the Hub under a naming scheme such as:
  - `YOUR_ORG/MergeVLA-SO101-pick-cube`
  - `YOUR_ORG/MergeVLA-SO101-push-cube`
  - `YOUR_ORG/MergeVLA-SO101-stack-cube`
- Optionally mirror the raw `.pt` files as Hub LFS artifacts for ablation reproducibility.

## Exporting to LeRobot format

After loading your checkpoint into a `MergeVLAPolicy` instance in Python, call:

```python
policy.save_pretrained("/path/to/export_dir")
```

That directory can be passed to:

```bash
lerobot-record --policy.path=/path/to/export_dir ...
```

Use **`--policy.path`** on the CLI (not `--policy.pretrained_path`); the latter is an internal config field set from `path`.

If your `.pt` structure differs, add a small loader script in your fork that builds the policy, loads weights, then runs `save_pretrained`.
