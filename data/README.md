# SpectraGuard Data Foundation Hierarchy

This directory serves as the centralized storage and validation subsystem for Phase 2 data management operations.

## Directory Tree Contract

* `raw/`: Immutable storage for raw physical camera stream captures and uncompressed test videos.
* `processed/`: Decoupled target space for formatted, downsampled, or channel-split visual blocks.
* `synthetic/`: Generated adversarial physics modifications (frequency distortion, noise injections).
* `fixtures/`: Static deterministic testing inputs used for baseline unit regression validation.
* `labels/`: Structured ground-truth target bounding parameters and physics defect parameters.
* `manifests/`: High-performance index maps connecting raw assets to processed variants and metadata labels.
* `reports/`: Automated PASS/FAIL evaluations, benchmark readouts, and model validation telemetry.
* `metadata/`: Descriptive parameters capturing camera specifications, ISO metrics, and environment logs.

## Integrity Rules
1. No modified binaries or assets are allowed in the `raw/` partition.
2. All inputs must be systematically declared via a valid manifest JSON file inside `manifests/`.
