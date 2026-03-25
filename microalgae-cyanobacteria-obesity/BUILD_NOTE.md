# BUILD NOTE

## Objective

Assemble a GitHub-ready public reproducibility repository aligned to the current Version 2 manuscript materials and the v17 technical freeze, while keeping the package reviewer-readable, editor-facing, and public-safe.

## Inputs used for this build

### Manuscript-facing inputs used for metadata, wording alignment, figures, and supplements

- `MS-Biology-Microalgae_and_obesity-Version2.docx`
- `Response to Reviewers _revision1.docx`
- `Supplementary_File_S1_Supplement_Version2.xlsx`
- `Supplementary_File_S2_ValidationAudit_Version2.xlsx` copied into the release under the filename `Supplementary_File_S2_ValidationAudit_Version2_sanitized.xlsx`
- `Supplementary_File_S3_Audit80_ActionLog_Version2.csv`
- `Supplementary_File_S4_PRISMA-ScR_Checklist_Version2.docx`
- `Supplementary_File_S5_MissingnessBias_Report_Version2.xlsx`
- `Figure_1.png`
- `Figure_2.png`
- `Figure_3.png`
- `Figure_4.png`
- `Figure_5.png`
- `Graphical Abstract-Biology-Microalgae_and_obesity_Version 2.png` copied into the release under the normalized filename `Graphical_Abstract-Biology-Microalgae_and_obesity_Version2.png`

### Technical inputs used for public-safe traceability tables

- `FT_Archive_Recovery_1715_patched_v17_afterPMCOfficialResidual2Final_META.zip`
- `Bai6_SourceOfTruth_v7_Package.zip`
- `Colab_PMCOfficial_Materialize_81_bundle.zip`
- `Colab_PMCOfficial_Unresolved5_v15_bundle.zip`
- `microalgae-cyanobacteria-obesity-public-reproducibility-repository.zip` used as the structural scaffold for this cleanup pass

## Assembly decisions

1. Title, author order, locked counts, and the evidence boundary were aligned to the supplied Version 2 manuscript materials.
2. Figures 1–5 were replaced with the supplied standalone PNG files.
3. The supplied graphical abstract PNG was added to `figures/` under the release filename `Graphical_Abstract-Biology-Microalgae_and_obesity_Version2.png`.
4. The S2 validation workbook was distributed under the public release filename `Supplementary_File_S2_ValidationAudit_Version2_sanitized.xlsx` to keep supplement naming consistent across the repository.
5. Inventory tables, release reports, and public-facing text were updated so that the package consistently reflects Version 2 supplements, Figures 1–5, the graphical abstract, and the v17 technical freeze.
6. Compiled Python cache files, junk files, and embedded archive files were removed from the delivered package.
7. The repository excludes source full texts and technical payload bundles.

## Provenance by release treatment

### Exact public copies

- `supplements/Supplementary_File_S1_Supplement_Version2.xlsx`
- `supplements/Supplementary_File_S3_Audit80_ActionLog_Version2.csv`
- `supplements/Supplementary_File_S4_PRISMA-ScR_Checklist_Version2.docx`
- `supplements/Supplementary_File_S5_MissingnessBias_Report_Version2.xlsx`
- `figures/Figure_1.png`
- `figures/Figure_2.png`
- `figures/Figure_3.png`
- `figures/Figure_4.png`
- `figures/Figure_5.png`

### Exact content copied under a public release filename

- `supplements/Supplementary_File_S2_ValidationAudit_Version2_sanitized.xlsx`
- `figures/Graphical_Abstract-Biology-Microalgae_and_obesity_Version2.png`

### Reconstructed for this public release

- repository-authored documentation;
- public-safe report-level logs and manifest tables aligned to the technical freeze;
- summary CSV files exported from the supplement workbooks;
- validation, package-hygiene, and smoke-test reports;
- release metadata files, scripts, and notebook content.

## Excluded from this repository

- source full-text payloads of screened literature;
- replacement or materialization bundles used only to obtain copyrighted source reports;
- manuscript submission files and response-letter files;
- other non-redistributable working files outside the public reproducibility layer.

## Remaining gaps

See `FINAL_PUBLIC_REPO_GAP_LIST.md`.
