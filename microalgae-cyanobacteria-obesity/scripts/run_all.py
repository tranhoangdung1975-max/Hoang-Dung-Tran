from __future__ import annotations

import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]


def run(script_name: str) -> None:
    subprocess.run([sys.executable, "-B", str(REPO_ROOT / "scripts" / script_name)], check=True)


def main() -> None:
    run("build_public_datasets.py")
    run("generate_release_reports.py")
    run("validate_public_release.py")
    run("smoke_test.py")


if __name__ == "__main__":
    main()
