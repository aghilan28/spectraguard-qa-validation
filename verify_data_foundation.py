import os
import sys
import subprocess


def run_check(name, script_path):
    print(f"\nEvaluating -> {name}")

    if not os.path.exists(script_path):
        print(f"FAIL: Core validation script missing at {script_path}")
        return False

    # Execute the subsystem validation via the active virtual environment interpreter
    result = subprocess.run(
        [sys.executable, script_path], capture_output=True, text=True, encoding="utf-8"
    )

    if result.returncode == 0:
        print(f"PASS: {name} validated successfully.")
        return True
    else:
        print(f"FAIL: {name} rejected.")
        print(
            f"--- DIAGNOSTIC TRACE ---\n{result.stdout}\n{result.stderr}------------------------"
        )
        return False


def verify_foundation():
    print("==================================================")
    print(" SPECTRAGUARD PHASE 2: DATA FOUNDATION VALIDATION ")
    print("==================================================")

    # Map all Phase 2 evaluation gateways
    validation_suite = [
        (
            "DATA-2 Manifest System",
            os.path.normpath("data/manifests/validate_manifest.py"),
        ),
        ("DATA-3 Dataset Pathing", os.path.normpath("validate_dataset.py")),
        (
            "DATA-4 Ground Truth Schema",
            os.path.normpath("data/labels/validate_labels.py"),
        ),
        (
            "DATA-6 Fixture Determinism",
            os.path.normpath("data/fixtures/validate_fixtures.py"),
        ),
        ("DATA-7 E3 Telemetry Sync", os.path.normpath("verify_e3_integration.py")),
    ]

    all_clear = True
    for name, path in validation_suite:
        if not run_check(name, path):
            all_clear = False

    print("\n==================================================")
    if all_clear:
        print("PHASE 2 STATUS: PASSED. Data Foundation READY for Phase 3.")
        return True
    else:
        print("PHASE 2 STATUS: FAILED. Architectural inconsistencies detected.")
        return False


if __name__ == "__main__":
    success = verify_foundation()
    sys.exit(0 if success else 1)
