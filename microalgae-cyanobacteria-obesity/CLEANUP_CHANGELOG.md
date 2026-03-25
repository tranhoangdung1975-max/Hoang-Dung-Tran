# CLEANUP CHANGELOG

## Scope of this cleanup pass

This package starts from the supplied public repository draft and repackages it as a GitHub-ready public reproducibility repository aligned to the Version 2 manuscript materials and the v17 technical freeze.

## Changes made

1. Replaced the numbered figure assets with the supplied standalone PNG files (`Figure_1.png`–`Figure_5.png`).
2. Added the supplied graphical abstract to `figures/Graphical_Abstract-Biology-Microalgae_and_obesity_Version2.png` and updated all figure inventories accordingly.
3. Standardized the supplement inventory to Version 2 naming throughout the repository, while keeping S2 under the public release filename `Supplementary_File_S2_ValidationAudit_Version2_sanitized.xlsx`.
4. Updated `README.md`, `CITATION.cff`, `.zenodo.json`, `BUILD_NOTE.md`, `VERSION_MAP.md`, `PUBLIC_RELEASE_CHECKLIST.md`, `FINAL_PUBLIC_REPO_GAP_LIST.md`, `docs/`, and `texts/` so the package reads as a public-facing GitHub-ready repository.
5. Simplified the public validation code so package-hygiene checks use neutral, generic rules rather than exposing non-public workflow wording inside the repository codebase.
6. Removed compiled Python cache directories (`__pycache__/`), bytecode files (`*.pyc`), and any embedded archive files from the delivered package.
7. Regenerated release inventories, reconstructed CSV summaries, manuscript-alignment checks, package-integrity checks, and the smoke-test report.

## Result

The delivered package now reflects:

- Version 2 supplements,
- Figures 1–5,
- the graphical abstract,
- locked counts `2651 / 1715 / 936 / 836 / 16`,
- the v17 technical freeze boundary, and
- only two mandatory public placeholders: `GITHUB_URL_PENDING` and `ZENODO_DOI_PENDING`.
