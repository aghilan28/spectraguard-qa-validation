import json
import os
import sys


def verify_e3_telemetry(file_path):
    print(f"Validating Edge Execution Event (E3) structural telemetry: {file_path}")

    if not os.path.exists(file_path):
        print(f"FAIL: Targeted E3 profile missing at {file_path}")
        return False

    try:
        with open(file_path, "r", encoding="utf-8-sig") as f:
            data = json.load(f)

        required_root_keys = [
            "event_id",
            "hardware_target",
            "firmware_version",
            "capture_profile",
            "session_telemetry",
            "linked_raw_asset",
        ]
        for key in required_root_keys:
            if key not in data:
                print(f"FAIL: E3 record missing architectural key: '{key}'")
                return False

        print("PASS: E3 recording integration schema validated successfully.")
        return True

    except json.JSONDecodeError as err:
        print(f"FAIL: Structural JSON parsing exception: {err}")
        return False


if __name__ == "__main__":
    target_profile = "data/metadata/e3_recording_schema.json"
    success = verify_e3_telemetry(target_profile)
    sys.exit(0 if success else 1)
