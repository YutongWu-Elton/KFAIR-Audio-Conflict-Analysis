# Paper repository refresh

This release reorganizes presentation and adds reproducibility tooling without changing historical experimental results.

- English paper-oriented README with final six-fold results.
- Citation metadata and explicit submitted-manuscript status.
- Table/figure-to-artifact index and documented dataset/split distinctions.
- Separate CPU verification and historical GPU workflow instructions.
- Portable standard-library Table 2 recomputation from saved predictions.
- Automatic Table 2 verification workflow.
- Checkpoint and source-provenance guides.
- Consolidated the experimental timeline and evidence map in the archive.
- Original snapshot retained at tag `research-snapshot-2026-09`.

## Checks performed on the server

- Recomputed all saved Table 2 aggregate fields from 11,520 prediction records.
- Verified fold membership, cell counts, seed coverage and duplicate identifiers.
- Verified local links in the new active documentation.
- Confirmed original experimental code, manifests, environment specifications, predictions and statistics were unchanged.

GPU training and inference were not rerun during this documentation release. The GitHub Actions workflow runs the portable check on future pushes; its remote execution status must be checked separately.
