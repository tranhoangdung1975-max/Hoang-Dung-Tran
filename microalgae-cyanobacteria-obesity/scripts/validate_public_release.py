from __future__ import annotations

from common import (
    ALLOWED_PENDING_TOKENS,
    NONPUBLIC_MARKER_PATTERNS,
    PENDING_TOKEN_PATTERN,
    PROHIBITED_FILE_SUBSTRINGS,
    REPO_ROOT,
    list_text_like_files,
    safe_text,
    write_markdown,
)


def main() -> None:
    marker_hits = []
    for path in list_text_like_files():
        rel = str(path.relative_to(REPO_ROOT))
        if rel == "data/outputs/reports/03_package_integrity_report.md":
            continue
        text = safe_text(path)
        for marker_name, pattern in NONPUBLIC_MARKER_PATTERNS.items():
            if pattern.search(text):
                marker_hits.append((rel, marker_name))

    file_hits = []
    embedded_archive_hits = []
    cache_hits = []
    blocked_extension_hits = []
    for path in REPO_ROOT.rglob("*"):
        if not path.is_file():
            continue
        rel = str(path.relative_to(REPO_ROOT))
        if "__pycache__" in rel or path.suffix.lower() in {".pyc", ".pyo"}:
            cache_hits.append(rel)
        if path.suffix.lower() == ".zip":
            embedded_archive_hits.append(rel)
        if path.suffix.lower() in {".pdf", ".xml", ".html"}:
            blocked_extension_hits.append(rel)
        for token in PROHIBITED_FILE_SUBSTRINGS:
            if token in path.name:
                file_hits.append(rel)

    pending_hits = []
    for path in list_text_like_files():
        rel = str(path.relative_to(REPO_ROOT))
        text = safe_text(path)
        for token in sorted(set(PENDING_TOKEN_PATTERN.findall(text))):
            if token not in ALLOWED_PENDING_TOKENS:
                pending_hits.append((rel, token))

    passed = not any([marker_hits, file_hits, embedded_archive_hits, cache_hits, blocked_extension_hits, pending_hits])

    lines = [
        "# Package integrity report",
        "",
        f"- Overall result: {'PASS' if passed else 'FAIL'}",
        f"- Nonpublic marker hits: {len(marker_hits)}",
        f"- Prohibited filename hits: {len(file_hits)}",
        f"- Embedded archive hits: {len(embedded_archive_hits)}",
        f"- Cache or bytecode hits: {len(cache_hits)}",
        f"- Blocked extension hits: {len(blocked_extension_hits)}",
        f"- Unexpected placeholder hits: {len(pending_hits)}",
        "",
    ]
    if marker_hits:
        lines.extend(["## Nonpublic marker hits", "", "| File | Marker |", "|---|---|"])
        for file, marker_name in marker_hits:
            lines.append(f"| `{file}` | `{marker_name}` |")
        lines.append("")
    if file_hits:
        lines.extend(["## Prohibited filename hits", ""])
        for file in file_hits:
            lines.append(f"- `{file}`")
        lines.append("")
    if embedded_archive_hits:
        lines.extend(["## Embedded archive hits", ""])
        for file in embedded_archive_hits:
            lines.append(f"- `{file}`")
        lines.append("")
    if cache_hits:
        lines.extend(["## Cache or bytecode hits", ""])
        for file in cache_hits:
            lines.append(f"- `{file}`")
        lines.append("")
    if blocked_extension_hits:
        lines.extend(["## Blocked extension hits", ""])
        for file in blocked_extension_hits:
            lines.append(f"- `{file}`")
        lines.append("")
    if pending_hits:
        lines.extend(["## Unexpected placeholder hits", "", "| File | Token |", "|---|---|"])
        for file, token in pending_hits:
            lines.append(f"| `{file}` | `{token}` |")
        lines.append("")
    if passed:
        lines.append("The repository passed the public package hygiene checks: no nonpublic markers were detected in repository-authored text, no prohibited technical bundle filenames were present, no embedded archives or bytecode caches were present, and only the allowed GitHub/Zenodo placeholders remained.")
    write_markdown("data/outputs/reports/03_package_integrity_report.md", "\n".join(lines))


if __name__ == "__main__":
    main()
