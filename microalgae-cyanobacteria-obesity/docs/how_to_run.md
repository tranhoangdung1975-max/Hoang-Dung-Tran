# How to run

## Requirements

- Python 3.11 or later
- Packages listed in `requirements.txt`

## Minimal setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Regenerate repository-authored outputs

```bash
python -B scripts/run_all.py
```

or

```bash
make all
```

## What the rerun does

The rerun script:

1. reloads the public canonical tables and supplement workbooks already included in the repository;
2. exports public summary CSV files to `data/outputs/reconstructed_data/`;
3. rebuilds repository-authored reports in `data/outputs/reports/`;
4. reruns package-hygiene checks and the smoke test.

## What the rerun does not do

The rerun does not:

- query the web;
- reopen report retrieval;
- download source full texts;
- modify the fixed included-study set.

## Reviewer path

A reviewer who only wants a quick inspection can open:

- `README.md`
- `data/canonical/locked_counts_summary.csv`
- `data/outputs/reports/01_manuscript_alignment_report.md`
- `data/outputs/reports/03_package_integrity_report.md`
- `notebooks/reviewer_walkthrough.ipynb`
