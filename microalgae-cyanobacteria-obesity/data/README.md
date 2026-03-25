# Data directory

This directory contains the public data layer used by the repository.

## Subdirectories

- `inputs/` contains public-safe report-level retrieval logs and the included-study index.
- `canonical/` contains sanitized report-level technical freeze tables and release metadata.
- `outputs/reference_locked/` contains inventories of the current release assets and locked count summaries.
- `outputs/reconstructed_data/` contains CSV exports and public summary tables regenerated from the included supplement files and canonical tables.
- `outputs/reports/` contains repository-authored validation, integrity, and smoke-test reports.

No source full-text payloads are stored in this directory.
