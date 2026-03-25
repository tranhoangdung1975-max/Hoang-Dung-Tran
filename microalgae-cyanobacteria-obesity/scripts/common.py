from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Dict, List

import openpyxl
import pandas as pd

REPO_ROOT = Path(__file__).resolve().parents[1]

ALLOWED_PENDING_TOKENS = {
    "GITHUB_URL_PENDING",
    "ZENODO_DOI_PENDING",
}

PROHIBITED_FILE_SUBSTRINGS = [
    "REPLACEMENTS",
    "PMC_REPL",
    "FT_PMCOfficial",
]

NONPUBLIC_MARKER_PATTERNS = {
    "staged_label_pattern": re.compile(r"\b[a-z]+_[a-z]+_[A-Z]{2,}\b"),
    "acronym_style_marker": re.compile(r"\b[A-Z]{2}-(?:assisted|title-only|title\+abstract|auto)\b"),
}

PENDING_TOKEN_PATTERN = re.compile(r"\b[A-Z0-9_]+_PENDING\b")

TEXT_LIKE_SUFFIXES = {".md", ".txt", ".csv", ".json", ".yml", ".yaml", ".py", ".ipynb", ".cff"}


def repo_path(*parts: str) -> Path:
    return REPO_ROOT.joinpath(*parts)


def read_csv(relpath: str) -> pd.DataFrame:
    return pd.read_csv(repo_path(relpath))


def write_markdown(relpath: str, text: str) -> None:
    repo_path(relpath).write_text(text.rstrip() + "\n", encoding="utf-8")


def load_metadata() -> Dict:
    return json.loads(repo_path("data/canonical/manuscript_metadata.json").read_text(encoding="utf-8"))


def xlsx_sheet_to_df(path: Path, sheet_name: str) -> pd.DataFrame:
    wb = openpyxl.load_workbook(path, data_only=True, read_only=True)
    ws = wb[sheet_name]
    rows = list(ws.iter_rows(values_only=True))
    if not rows:
        return pd.DataFrame()
    header = list(rows[0])
    data = rows[1:]
    while header and header[-1] is None:
        header = header[:-1]
        data = [r[:len(header)] for r in data]
    return pd.DataFrame(data, columns=header)


def list_text_like_files() -> List[Path]:
    files: List[Path] = []
    for path in REPO_ROOT.rglob("*"):
        if not path.is_file():
            continue
        if path.suffix.lower() in TEXT_LIKE_SUFFIXES or path.name in {".zenodo.json", "Makefile"}:
            files.append(path)
    return files


def safe_text(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        return path.read_text(encoding="utf-8", errors="ignore")
