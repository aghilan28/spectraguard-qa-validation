import json
import os
import sys


def validate_fixtures(fixture_dir):
    print(f"Analyzing static test fixtures in: {fixture_dir}")

    pattern_file = os.path.join(fixture_dir, "static_test_pattern.json")
    if not os.path.exists(pattern_file):
        print(f"FAIL: Required static fixture missing at {pattern_file}")
        return False

    try:
        # utf-8-sig ensures safe reading on Windows if a BOM is injected
        with open(pattern_file, "r", encoding="utf-8-sig") as f:
            data = json.load(f)

        required_keys = ["fixture_id", "resolution", "channels", "data"]
        for key in required_keys:
            if key not in data:
                print(f"FAIL: Fixture missing required key: '{key}'")
                return False

        if data["resolution"] != [4, 4] or len(data["data"]) != 4:
            print(
                "FAIL: Fixture data structure violates deterministic shape constraints."
            )
            return False

        print("PASS: Fixture baseline organization validated successfully.")
        return True

    except json.JSONDecodeError as err:
        print(f"FAIL: Valid JSON formatting broken: {err}")
        return False
    except Exception as err:
        print(f"FAIL: Unexpected error during validation: {err}")
        return False


if __name__ == "__main__":
    target_dir = "data/fixtures"
    success = validate_fixtures(target_dir)
    sys.exit(0 if success else 1)
