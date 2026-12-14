# Repository maintenance

## Paper companion layout

The repository provides a paper overview, citation metadata, experiment entry points, data/model provenance, learned repair checkpoints and machine-readable results. Technical reports retain detailed methods and intermediate findings.

## December 2026 cleanup

- Removed internal presentation outlines and redundant archived script copies.
- Renamed technical reports by experimental subject and replaced duplicated report embeddings with links.
- Removed writing-oriented instructions while retaining experimental interpretations and limitations.
- Separated upstream documentation from the project source guide and retained upstream attribution.
- Repaired report figure links and refreshed the tracked-file inventory and checksums.
- Added a repository integrity check alongside saved-result recomputation.
- Kept original materials in server-side backups and Git history.

Valid experimental predictions, statistics, learned checkpoints, data manifests and environment records are preserved. Two failed API/message-format trial outputs were removed from the published result set.

## Verification scope

CPU checks cover repository links and file integrity, and recompute Table 2 from 11,520 saved predictions. GPU training and inference were not rerun for this repository cleanup. Historical GPU runners still require the runtime paths and model-specific environments documented in the reproduction guide.
