# Real-world deployment (SO-101 + MergeVLA)

This document complements the [MergeVLA project page](https://mergevla.github.io/) with **repository-specific** setup for the SO-101 follower arm using this LeRobot fork.

## Prerequisites

- SO-101 hardware assembled and calibrated per [LeRobot SO-101 documentation](https://huggingface.co/docs/lerobot/so101)
- USB connection to the follower arm and a working camera (OpenCV index or device path)
- NVIDIA GPU recommended for VLA inference latency
- Conda environment with this package installed (see main README)

## Install this fork

From the repository root:

```bash
conda activate lerobot
cd lerobot
pip install -e ".[smolvla,feetech]"
```

`feetech` is required for SO-100 / SO-101 bus servos. Adjust extras if you use a different robot.

## Policy path

Use a directory produced by `policy.save_pretrained()` or downloaded from the Hugging Face Hub — **not** the raw `.pt` files unless you have a loader that exports them first (see [CHECKPOINTS.md](./CHECKPOINTS.md)).

Example:

```bash
export POLICY_DIR=/path/to/mergevla_so101_pretrained   # config.json + model.safetensors
```

## Task language

VLAs are sensitive to instruction wording. Use the **same task strings** you used during dataset collection and training. The MergeVLA real-world experiments include skills analogous to:

| Skill (paper / page) | Example instruction (tune to your dataset) |
|----------------------|--------------------------------------------|
| Pick cube | “Pick up the cube and place it in the target zone.” |
| Push cube | “Push the cube to the marked location.” |
| Stack cube | “Stack the cube on top of the other cube.” |

Replace with the exact English strings from your recorded dataset metadata.

## Example: record / eval loop with policy

Adapt ports, camera index, robot id, and `POLICY_DIR` to your setup:

```bash
lerobot-record \
  --robot.type=so101_follower \
  --robot.port=/dev/ttyACM0 \
  --robot.id=my_follower \
  --robot.cameras='{ front: {type: opencv, index_or_path: 0, width: 640, height: 480, fps: 30}}' \
  --dataset.single_task="YOUR_TASK_STRING_HERE" \
  --dataset.repo_id=${HF_USER}/mergevla_so101_eval_run \
  --dataset.episode_time_s=60 \
  --dataset.num_episodes=10 \
  --policy.path=${POLICY_DIR}
```

Log in to Hugging Face (`huggingface-cli login`) if you push datasets or pull private models.

## Safety

- Start with low speed, clear workspace, and easy e-stop (power cut / software estop if available).
- Keep hands outside the workspace during autonomous runs.
- Validate joint limits and gripper commands in teleop before enabling policy control.
- Prefer short episodes and manual reset between trials until behavior is predictable.

## References

- [MergeVLA project page](https://mergevla.github.io/)
- [arXiv:2511.18810](https://arxiv.org/abs/2511.18810)
- [LeRobot docs](https://huggingface.co/docs/lerobot/index)
