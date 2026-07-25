import json
import os
import sys


def validate_label_schema(file_path):
    print(f"Analyzing ground truth label schema: {file_path}")

    if not os.path.exists(file_path):
        print(f"FAIL: Targeted label file does not exist at {file_path}")
        return False

    try:
        # utf-8-sig ensures safe reading on Windows if a BOM is injected
        with open(file_path, "r", encoding="utf-8-sig") as f:
            data = json.load(f)

        required_root_keys = [
            "schema_version",
            "asset_id",
            "frame_resolution",
            "defects",
        ]

        for key in required_root_keys:
            if key not in data:
                print(f"FAIL: Root missing required contract key: '{key}'")
                return False

        if not isinstance(data["defects"], list):
            print("FAIL: Core defects map must be a list structure.")
            return False

        required_defect_keys = [
            "type",
            "severity",
            "temporal_range_ms",
            "spatial_bbox",
            "fft_anomaly_band",
        ]

        for index, defect in enumerate(data["defects"]):
            for key in required_defect_keys:
                if key not in defect:
                    print(
                        f"FAIL: Defect array [{index}] missing constraint key: '{key}'"
                    )
                    return False

        print("PASS: Ground truth schema validation completed successfully.")
        return True

    except json.JSONDecodeError as err:
        print(f"FAIL: Valid JSON formatting broken: {err}")
        return False


if __name__ == "__main__":
    target_label = "data/labels/schema.template.json"
    success = validate_label_schema(target_label)
    sys.exit(0 if success else 1)
