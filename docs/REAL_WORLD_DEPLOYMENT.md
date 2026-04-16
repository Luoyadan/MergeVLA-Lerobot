# Real-world deployment (SO-101 + MergeVLA)

This document complements the [MergeVLA project page](https://mergevla.github.io/) with **repository-specific** setup for the SO-101 follower arm.

**Policy backend:** install and run the **`mergevla`** policy from `source_code/src/lerobot/policies/mergevla/` (Prismatic-style VLM + **LoRA / PEFT**). Config JSON may say `"type": "mergevla"` or legacy **`"type": "adapter"`** — both load the same code path. This is **not** Hugging Face **SmolVLA** (`smolvla`) and not the standalone [VLA-Adapter](https://github.com/OpenHelix-Team/VLA-Adapter) repository.

## Prerequisites

- SO-101 hardware assembled and calibrated per [LeRobot SO-101 documentation](https://huggingface.co/docs/lerobot/so101)
- USB connection to the follower arm and cameras exposed as **`observation.images.top`** and **`observation.images.wrist`** (see `mergevla` `encode_obs` in `modeling_mergevla.py`)
- NVIDIA GPU strongly recommended
- Conda environment (e.g. `conda activate lerobot`)

## Install

From the **distribution root**:

```bash
conda activate lerobot
cd source_code
pip install -e ".[mergevla,feetech]"
```

`feetech` drives SO-100 / SO-101 servos. Add other extras from `pyproject.toml` if your setup needs them.

## Policy path

The **`lerobot-record` CLI** uses **`--policy.path=...`** (not `--policy.pretrained_path`). That argument is the folder with your export; LeRobot then sets `policy.pretrained_path` internally.

**Typical contents of that folder**

- `config.json` with `"type": "mergevla"` (preferred) or legacy `"adapter"`
- `model.safetensors` (and/or shards listed in the config)
- Optional **`lora_adapter/`** with PEFT weights (`adapter_model.safetensors`, etc.) when you trained with LoRA

Use **`huggingface-cli download`** or your own training export — this distribution repo does not ship task weights.

## Task language

Use the **same** instruction strings as in training. Example skill wording (tune to your dataset):

| Skill | Example instruction |
|-------|---------------------|
| Pick cube | “Pick up the cube and place it in the target zone.” |
| Push cube | “Push the cube to the marked location.” |
| Stack cube | “Stack the cube on top of the other cube.” |

## Example: `lerobot-record` (SO-101 + MergeVLA)

Use **top** and **wrist** camera keys to match `mergevla` `encode_obs`. Adjust ports, indices, and paths for your machine.

```bash
lerobot-record \
  --robot.type=so101_follower \
  --robot.port=/dev/tty.usbmodem5A7A0570661 \
  --robot.cameras='{"top":{"type":"opencv","index_or_path":1,"width":1280,"height":720,"fps":20,"warmup_s":5},"wrist":{"type":"opencv","index_or_path":0,"width":640,"height":480,"fps":20,"warmup_s":5}}' \
  --robot.id=so101_follower \
  --display_data=false \
  --dataset.repo_id=yadan0418/eval_so101_pickcube_finetune \
  --dataset.single_task="pick the cube and place into the black box" \
  --policy.path=/path/to/source_code/src/lerobot/policies/mergevla/checkpoints_new/pickcube
```

**Important:** use **`--policy.path=...`** on the command line. A flag like `--policy.pretrained_path=...` is **not** what `RecordConfig` uses to call `PreTrainedConfig.from_pretrained` in this tree—`pretrained_path` is a **Python field** filled after `path` is parsed.

If your checkpoints still live under an old folder name, point `policy.path` there until you move them, for example:

`.../policies/mergevla/checkpoints_new/pickcube` (current package layout) or `.../policies/adapter/checkpoints_new/pickcube` (legacy path on disk only).

Log in to Hugging Face (`huggingface-cli login`) if you push datasets or pull private checkpoints.

## Safety

- Clear workspace, slow motions first, physical e-stop ready.
- Validate teleop and limits before autonomous runs.
- Prefer short episodes until behavior is predictable.

## References

- [MergeVLA project page](https://mergevla.github.io/)
- [arXiv:2511.18810](https://arxiv.org/abs/2511.18810)
- [LeRobot docs](https://huggingface.co/docs/lerobot/index)
