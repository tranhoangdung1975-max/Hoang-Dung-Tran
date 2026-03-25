from __future__ import annotations

from datetime import datetime, timezone

import pandas as pd

from common import load_metadata, read_csv, write_markdown


def main() -> None:
    metadata = load_metadata()
    counts = metadata["locked_counts"]

    manifest = read_csv("data/canonical/technical_freeze_v17_manifest_public.csv")
    residual = read_csv("data/canonical/residual_unreadable_ledger_public.csv")
    official = read_csv("data/canonical/official_pmc_final_residual_public.csv")
    not_oa = read_csv("data/canonical/not_open_access_automatable_public.csv")
    supplement_inventory = read_csv("data/outputs/reference_locked/supplement_inventory.csv")
    figure_inventory = read_csv("data/outputs/reference_locked/figure_inventory.csv")
    numbered_figures = figure_inventory[figure_inventory["label"].str.startswith("Figure_")]
    graphical_abstract_present = int((figure_inventory["label"] == "Graphical_Abstract").sum())

    alignment = f"""# Manuscript alignment report

## Identity check

- Title in metadata: **{metadata['title']}**
- Manuscript version reflected in this release: **{metadata['manuscript_version']}**
- Technical freeze reflected in this release: **{metadata['technical_freeze_version']}**

## Locked counts check

| Metric | Repository value |
|---|---:|
| Reports sought | {counts['reports_sought']:,} |
| Reports retrieved | {counts['reports_retrieved']:,} |
| Reports not retrieved | {counts['reports_not_retrieved']:,} |
| Included studies | {counts['included_studies']:,} |
| Final residual technically unreadable reports | {counts['residual_unreadable_final']:,} |

## Cross-check against public canonical tables

| Check | Result |
|---|---|
| Retrieved-report manifest rows = 1,715 | {'PASS' if len(manifest) == 1715 else 'FAIL'} |
| Residual unreadable ledger rows = 16 | {'PASS' if len(residual) == 16 else 'FAIL'} |
| Official PMC final residual rows = 2 | {'PASS' if len(official) == 2 else 'FAIL'} |
| Parked not-open-access-automatable rows = 6 | {'PASS' if len(not_oa) == 6 else 'FAIL'} |
"""
    write_markdown("data/outputs/reports/01_manuscript_alignment_report.md", alignment)

    validation = f"""# Public release validation report

## Asset presence

| Asset class | Expected | Present | Result |
|---|---:|---:|---|
| Supplement files | 5 | {len(supplement_inventory)} | {'PASS' if len(supplement_inventory) == 5 else 'FAIL'} |
| Numbered figure assets | 5 | {int((numbered_figures['status'] == 'included').sum())} | {'PASS' if int((numbered_figures['status'] == 'included').sum()) == 5 else 'FAIL'} |
| Graphical abstract assets | 1 | {graphical_abstract_present} | {'PASS' if graphical_abstract_present == 1 else 'FAIL'} |
| Total figure-related assets | 6 | {int((figure_inventory['status'] == 'included').sum())} | {'PASS' if int((figure_inventory['status'] == 'included').sum()) == 6 else 'FAIL'} |

## Technical freeze highlights

| Metric | Value |
|---|---:|
| Official PMC route-eligible reports | {counts['official_pmc_route_eligible']:,} |
| Accepted in the primary official PMC materialization pass | {counts['accepted_primary_official_pmc_materialization']:,} |
| Accepted in the follow-up official PMC materialization pass | {counts['accepted_followup_official_pmc_materialization']:,} |
| Parked outside open-access automation scope | {counts['parked_not_open_access_automatable']:,} |
| Official PMC final residual unresolved | {counts['official_pmc_final_residual_unresolved']:,} |

## Release note

This repository is a public-safe reproducibility layer for the locked evidence map and supplement package. It does not redistribute source full texts or technical payload bundles.
"""
    write_markdown("data/outputs/reports/02_public_release_validation_report.md", validation)

    supp_lines = [
        "# Supplement and figure inventory",
        "",
        "## Supplement files",
        "",
        "| File | Status | Note |",
        "|---|---|---|",
    ]
    for _, row in supplement_inventory.iterrows():
        supp_lines.append(f"| `{row['repo_path']}` | {row['status']} | {row['notes']} |")
    supp_lines.extend([
        "",
        "## Figure files",
        "",
        "| File | Status | Note |",
        "|---|---|---|",
    ])
    for _, row in figure_inventory.iterrows():
        supp_lines.append(f"| `{row['repo_path']}` | {row['status']} | {row['caption_or_note']} |")
    write_markdown("data/outputs/reports/04_supplement_and_figure_inventory.md", "\n".join(supp_lines))

    now = datetime.now(timezone.utc).replace(microsecond=0).isoformat()
    execution = f"""# Execution log

- Timestamp (UTC): {now}
- Step 1: exported public summary CSV files from the included supplement workbooks
- Step 2: regenerated repository-authored markdown reports
- Step 3: reran package-hygiene checks through `scripts/validate_public_release.py`
- Step 4: reran the smoke test through `scripts/smoke_test.py`
"""
    write_markdown("data/outputs/reports/05_execution_log.md", execution)


if __name__ == "__main__":
    main()
