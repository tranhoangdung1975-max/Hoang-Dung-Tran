from __future__ import annotations

import pandas as pd

from common import REPO_ROOT, write_markdown


def main() -> None:
    checks = []
    checks.append(("README present", (REPO_ROOT / "README.md").exists()))
    checks.append(("Five numbered figure files present", len(list((REPO_ROOT / "figures").glob("Figure_*.png"))) == 5))
    checks.append(("Graphical abstract present", (REPO_ROOT / "figures" / "Graphical_Abstract-Biology-Microalgae_and_obesity_Version2.png").exists()))
    checks.append(("Five supplement files present", len([p for p in (REPO_ROOT / "supplements").iterdir() if p.is_file() and p.name != "README.md"]) == 5))
    checks.append(("Manifest rows = 1715", len(pd.read_csv(REPO_ROOT / "data/canonical/technical_freeze_v17_manifest_public.csv")) == 1715))
    checks.append(("Residual ledger rows = 16", len(pd.read_csv(REPO_ROOT / "data/canonical/residual_unreadable_ledger_public.csv")) == 16))
    checks.append(("Official PMC final residual rows = 2", len(pd.read_csv(REPO_ROOT / "data/canonical/official_pmc_final_residual_public.csv")) == 2))
    checks.append(("Parked not-open-access-automatable rows = 6", len(pd.read_csv(REPO_ROOT / "data/canonical/not_open_access_automatable_public.csv")) == 6))

    passed = all(result for _, result in checks)
    lines = [
        "# Smoke test report",
        "",
        f"- Overall result: {'PASS' if passed else 'FAIL'}",
        "",
        "| Check | Result |",
        "|---|---|",
    ]
    for label, result in checks:
        lines.append(f"| {label} | {'PASS' if result else 'FAIL'} |")
    write_markdown("data/outputs/reports/06_smoke_test_report.md", "\n".join(lines))


if __name__ == "__main__":
    main()
