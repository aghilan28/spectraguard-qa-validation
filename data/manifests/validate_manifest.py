import json
import os
import sys


def validate_manifest_schema(file_path):
    print(f"Analyzing template schema mapping: {file_path}")

    if not os.path.exists(file_path):
        print(f"FAIL: Targeted manifest file does not exist at {file_path}")
        return False

    try:
        # utf-8-sig safely ignores the Byte Order Mark injected by PowerShell
        with open(file_path, "r", encoding="utf-8-sig") as f:
            data = json.load(f)

        required_root_keys = ["dataset_version", "generated_at", "entries"]
        required_entry_keys = [
            "asset_id",
            "raw_path",
            "processed_path",
            "synthetic_variants",
            "labels_path",
            "metadata",
        ]

        # Root-level contract verification
        for key in required_root_keys:
            if key not in data:
                print(f"FAIL: Root missing contract key requirement: '{key}'")
                return False

        # Sub-entry element compliance check
        if not isinstance(data["entries"], list) or len(data["entries"]) == 0:
            print("FAIL: Core entries map is empty or malformed.")
            return False

        for index, entry in enumerate(data["entries"]):
            for key in required_entry_keys:
                if key not in entry:
                    print(
                        f"FAIL: Entry {index} missing standard constraint key: '{key}'"
                    )
                    return False

        print("PASS: Centralized Manifest validation contract completed successfully.")
        return True

    except json.JSONDecodeError as err:
        print(f"FAIL: Valid JSON formatting broken: {err}")
        return False


if __name__ == "__main__":
    success = validate_manifest_schema("data/manifests/manifest.template.json")
    sys.exit(0 if success else 1)
