#!/usr/bin/env python3
"""
Debug script for recording with SO101 robot using MergeVLA (`mergevla` / legacy `adapter`) policy.

This script is equivalent to running:
    lerobot-record \
        --robot.type=so101_follower \
        --robot.port=/dev/tty.usbmodem5A7A0570661 \
        --robot.cameras='{"top":{"type":"opencv","index_or_path":1,"width":640,"height":480,"fps":30,"warmup_s":2},"wrist":{"type":"opencv","index_or_path":0,"width":640,"height":480,"fps":30,"warmup_s":2}}' \
        --robot.id=so101_follower \
        --display_data=true \
        --dataset.repo_id=yadan0418/eval_so101_pick \
        --dataset.single_task="pick the cube and place into the black box" \
        --policy.path=/path/to/your/pretrained_model_dir

Usage:
    python debug_record.py

To customize, modify the constants below.
"""

import sys
from pathlib import Path

# ===== Configuration Constants - Modify these for debugging =====
ROBOT_PORT = "/dev/tty.usbmodem5A7A0570661"
ROBOT_ID = "so101_follower"
POLICY_PATH = ""  # Set to your exported checkpoint directory (config.json + model.safetensors)
DATASET_REPO_ID = "yadan0418/eval_so101_merge_TA_pushcube"
SINGLE_TASK = "push the cube"
DISPLAY_DATA = True

# Add src directory to path to ensure imports work
# File is at: lerobot/src/lerobot/scripts/debug_record.py
# We need: lerobot/src/ in the path to import from lerobot package
sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from lerobot.cameras.opencv.configuration_opencv import OpenCVCameraConfig
from lerobot.robots.so101_follower.config_so101_follower import SO101FollowerConfig
from lerobot.scripts.lerobot_record import DatasetRecordConfig, RecordConfig, record
from lerobot.utils.import_utils import register_third_party_devices


def main():
    """Main function to set up and run the record function."""
    # Register third-party devices
    register_third_party_devices()

    # ===== Robot Configuration =====
    # Parse cameras JSON
    cameras_json = {
        "top": {
            "type": "opencv",
            "index_or_path": 0,
            "width": 640,
            "height": 480,
            "fps": 20,
            "warmup_s": 5
        },
        "wrist": {
            "type": "opencv",
            "index_or_path": 1,
            "width": 640,
            "height": 480,
            "fps": 20,
            "warmup_s": 5
        }
    }

    # Create camera configs
    cameras = {}
    for name, cam_cfg in cameras_json.items():
        cameras[name] = OpenCVCameraConfig(
            index_or_path=cam_cfg["index_or_path"],
            fps=cam_cfg["fps"],
            width=cam_cfg["width"],
            height=cam_cfg["height"],
            warmup_s=cam_cfg.get("warmup_s", 1),
        )

    # Create robot config
    robot_config = SO101FollowerConfig(
        id='so101_follower',
        port=ROBOT_PORT,
        cameras=cameras
    )

    # ===== Dataset Configuration =====
    dataset_config = DatasetRecordConfig(
        repo_id=DATASET_REPO_ID,
        single_task=SINGLE_TASK,
        fps=20,
        episode_time_s=60,
        reset_time_s=5,
        num_episodes=20,
        video=True,
        push_to_hub=True,
        private=False
    )

    # ===== Policy Configuration =====
    if not POLICY_PATH:
        print("[ERROR] Set POLICY_PATH in debug_record.py to your pretrained model directory.")
        sys.exit(1)
    policy_path = Path(POLICY_PATH)

    if not policy_path.exists():
        print(f"[ERROR] Policy path does not exist: {policy_path}")
        print("[INFO] Please ensure the checkpoint has been downloaded to this location.")
        sys.exit(1)

    from lerobot.configs.policies import PreTrainedConfig

    policy_config = PreTrainedConfig.from_pretrained(policy_path)
    policy_config.pretrained_path = str(policy_path)

    # ===== Record Configuration =====
    record_config = RecordConfig(
        robot=robot_config,
        dataset=dataset_config,
        teleop=None,  # Using policy, not teleop
        policy=policy_config,  # Set policy directly
        display_data=DISPLAY_DATA,
        play_sounds=True,
        resume=False,
    )

    # ===== Print Configuration =====
    print("=" * 80)
    print("Recording Configuration")
    print("=" * 80)
    print(f"Robot Type: {robot_config.type}")
    print(f"Robot Port: {robot_config.port}")
    print(f"Robot ID: {robot_config.id}")
    print(f"Cameras: {list(cameras.keys())}")
    print(f"Dataset Repo: {dataset_config.repo_id}")
    print(f"Task: {dataset_config.single_task}")
    print(f"Policy Path: {policy_path}")
    print(f"Display Data: {record_config.display_data}")
    print("=" * 80)
    print()

    # ===== Run Recording =====
    try:
        dataset = record(record_config)
        print("\n[SUCCESS] Recording completed!")
        print(f"Dataset saved with {dataset.num_episodes} episodes")
    except KeyboardInterrupt:
        print("\n[INFO] Recording interrupted by user")
        sys.exit(0)
    except Exception as e:
        print(f"\n[ERROR] Recording failed: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()

