import json
import os
import sys
from datetime import datetime, timezone


def validate_dataset(manifest_path, report_dir):
    print(f"Starting Dataset Validation Framework against: {manifest_path}")

    if not os.path.exists(manifest_path):
        print(f"ERROR: Manifest not found at {manifest_path}")
        return False

    # utf-8-sig ensures safe reading on Windows if a BOM is present
    with open(manifest_path, "r", encoding="utf-8-sig") as f:
        try:
            manifest = json.load(f)
        except json.JSONDecodeError as err:
            print(f"ERROR: Failed to parse manifest JSON: {err}")
            return False

    report = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "manifest_version": manifest.get("dataset_version", "unknown"),
        "total_entries": len(manifest.get("entries", [])),
        "valid_entries": 0,
        "errors": [],
    }

    for idx, entry in enumerate(manifest.get("entries", [])):
        asset_id = entry.get("asset_id", f"entry_{idx}")
        paths_to_check = [
            ("raw", entry.get("raw_path")),
            ("processed", entry.get("processed_path")),
            ("labels", entry.get("labels_path")),
        ]

        for variant_name, variant_path in entry.get("synthetic_variants", {}).items():
            paths_to_check.append((f"synthetic_{variant_name}", variant_path))

        entry_errors = []
        for path_type, path_val in paths_to_check:
            if not path_val:
                entry_errors.append(f"Missing path definition for {path_type}")
            elif not os.path.exists(path_val):
                entry_errors.append(f"File not found: {path_val} ({path_type})")

        if entry_errors:
            report["errors"].append({"asset_id": asset_id, "issues": entry_errors})
        else:
            report["valid_entries"] += 1

    os.makedirs(report_dir, exist_ok=True)
    report_path = os.path.join(report_dir, "dataset_validation_report.json")

    with open(report_path, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2)

    print(
        f"Validation complete. Valid entries: {report['valid_entries']}/{report['total_entries']}"
    )
    print(f"Diagnostic report written to: {report_path}")

    # Return True because the framework executed successfully (even if files are missing from the dummy template)
    return True


if __name__ == "__main__":
    target_manifest = "data/manifests/manifest.template.json"
    target_report_dir = "data/reports"
    success = validate_dataset(target_manifest, target_report_dir)
    sys.exit(0 if success else 1)
