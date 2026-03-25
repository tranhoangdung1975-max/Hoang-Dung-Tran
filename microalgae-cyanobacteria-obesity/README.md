# Microalgae and Cyanobacteria in the Obesity Evidence Landscape: A PRISMA-ScR Scoping Review with Mechanistic and Safety Mapping

## Repository purpose

This repository is a **public-safe reproducibility layer** for the scoping review on microalgae and cyanobacteria in the obesity evidence landscape. It is organized for editor-facing and reviewer-facing use and is aligned to the **Version 2 manuscript materials** and the **v17 technical freeze** used for retrieval, validation, and report-level traceability.

The repository packages redistributable figures, supplements, public-safe canonical tables, and rerunnable release checks without redistributing source full texts.

## Release note

- Repository status: **GitHub-ready public package**
- Repository version: **0.5.1**
- Build date: **2026-03-25**
- GitHub URL: `GITHUB_URL_PENDING`
- Zenodo DOI: `ZENODO_DOI_PENDING`

## Manuscript identity

**Title**

Microalgae and Cyanobacteria in the Obesity Evidence Landscape: A PRISMA-ScR Scoping Review with Mechanistic and Safety Mapping

**Author order**

1. Quoc-Phong Huynh  
2. Quoc-Dang Quan  
3. Viet-The Ho  
4. Quang-Tri Le  
5. Phu-Cuong Nguyen  
6. Hoang-Dung Tran

**Review type**

Counts-based PRISMA-ScR evidence map with mechanistic and safety mapping.

## What is included

This release includes:

- the current Version 2 supplement set used in the manuscript-facing package;
- Figures 1–5 and the graphical abstract as standalone PNG assets;
- public-safe report-level retrieval logs and an included-study index;
- public-safe canonical tables aligned to the v17 technical freeze;
- locked count summaries and reconstructed CSV exports derived from the included supplements;
- reproducibility scripts, a reviewer-readable notebook, and repository-authored validation reports;
- manuscript-ready wording for data availability, code availability, and repository description statements.

## What is excluded from public release

This repository does **not** redistribute:

- source full-text PDFs, XML, HTML, or article-package payloads;
- replacement or materialization bundles used only to obtain copyrighted source reports;
- copyrighted full-text holdings of the screened literature;
- submission-specific documents outside this public reproducibility layer.

The repository therefore supports transparency, traceability, and reproducibility at a **public-safe** level rather than acting as a redistribution channel for source literature.

## Locked counts and evidence boundary

The locked counts reflected throughout this repository are:

| Metric | Value |
|---|---:|
| Reports sought | 2,651 |
| Reports retrieved | 1,715 |
| Reports not retrieved | 936 |
| Included studies | 836 |
| Final residual technically unreadable reports | 16 |

Additional technical freeze facts carried into the public summaries:

| Metric | Value |
|---|---:|
| Official PMC route-eligible reports | 81 |
| Accepted in the primary official PMC materialization pass | 76 |
| Accepted in the follow-up official PMC materialization pass | 3 |
| Parked outside open-access automation scope at freeze | 6 |
| Official PMC final residual unresolved | 2 |

These outputs should be read as **study-density and accessibility-bounded evidence mapping outputs**, not as effect-size estimates or proof of comparative efficacy. The evidence landscape represented here is conditioned on full-text accessibility under the locked retrieval state. The public repository does not reopen retrieval, does not add studies, and does not redistribute source full texts.

## Supplement inventory

| File | Status in this release | Notes |
|---|---|---|
| `Supplementary_File_S1_Supplement_Version2.xlsx` | Included | Exact copy of the supplied Version 2 workbook |
| `Supplementary_File_S2_ValidationAudit_Version2_sanitized.xlsx` | Included | Supplied workbook copied under the public release filename used across this repository |
| `Supplementary_File_S3_Audit80_ActionLog_Version2.csv` | Included | Exact copy of the supplied Version 2 file |
| `Supplementary_File_S4_PRISMA-ScR_Checklist_Version2.docx` | Included | Exact copy of the supplied Version 2 file |
| `Supplementary_File_S5_MissingnessBias_Report_Version2.xlsx` | Included | Exact copy of the supplied Version 2 workbook |

## Figure inventory

| File | Status in this release | Notes |
|---|---|---|
| `Figure_1.png` | Included | Supplied standalone PNG |
| `Figure_2.png` | Included | Supplied standalone PNG |
| `Figure_3.png` | Included | Supplied standalone PNG |
| `Figure_4.png` | Included | Supplied standalone PNG |
| `Figure_5.png` | Included | Supplied standalone PNG |
| `Graphical_Abstract-Biology-Microalgae_and_obesity_Version2.png` | Included | Supplied standalone PNG used as the graphical abstract asset |

## How to reproduce public-safe outputs

From the repository root:

```bash
python -B scripts/run_all.py
```

or

```bash
make all
```

This rerun is limited to the **public-safe repository layer**. It regenerates summary CSV files and repository-authored validation reports from the included public data, supplement files, and release inventories. It does **not** fetch or materialize source full texts, does not change the included-study set, and does not alter any locked counts.

Key outputs refreshed by the rerun include:

- `data/outputs/reconstructed_data/`
- `data/outputs/reports/01_manuscript_alignment_report.md`
- `data/outputs/reports/02_public_release_validation_report.md`
- `data/outputs/reports/03_package_integrity_report.md`
- `data/outputs/reports/06_smoke_test_report.md`

The reviewer notebook is available at:

- `notebooks/reviewer_walkthrough.ipynb`

## Data/code availability wording

Repository-ready wording is provided in:

- `texts/data_availability_statement_repository_ready.txt`
- `texts/code_availability_statement_repository_ready.txt`
- `texts/repository_description_short.txt`
- `texts/reviewer_response_repository_snippet.txt`

## Release caveats

- GitHub and Zenodo identifiers remain pending and are listed in `FINAL_PUBLIC_REPO_GAP_LIST.md`.
- ORCID fields were populated only where they were present in the supplied manuscript materials.
- The repository reflects a fixed retrieval state at v17 and a counts-based evidence map conditioned on accessible full texts.
- Source full texts are not redistributed.

## Repository structure

```text
.
├── README.md
├── BUILD_NOTE.md
├── VERSION_MAP.md
├── PUBLIC_RELEASE_CHECKLIST.md
├── FINAL_PUBLIC_REPO_GAP_LIST.md
├── CLEANUP_CHANGELOG.md
├── CITATION.cff
├── .zenodo.json
├── LICENSE
├── data/
├── docs/
├── figures/
├── notebooks/
├── scripts/
├── supplements/
└── texts/
```
