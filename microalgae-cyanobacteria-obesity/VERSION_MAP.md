# VERSION MAP

| Source material | Role in build | Release destination | Treatment |
|---|---|---|---|
| `microalgae-cyanobacteria-obesity-public-reproducibility-repository.zip` | Base package | Current repository tree | Structural scaffold cleaned, updated, and repackaged |
| `MS-Biology-Microalgae_and_obesity-Version2.docx` | Metadata and wording source | `README.md`, `CITATION.cff`, `.zenodo.json`, `data/canonical/manuscript_metadata.json`, `docs/`, `texts/` | Parsed for title, author order, counts, and release wording alignment |
| `Response to Reviewers _revision1.docx` | Release wording cross-check | `README.md`, `BUILD_NOTE.md`, `docs/`, `texts/` | Used to keep the public package aligned with the current revision narrative |
| `Supplementary_File_S1_Supplement_Version2.xlsx` | Locked supplement | `supplements/Supplementary_File_S1_Supplement_Version2.xlsx` | Exact copy |
| `Supplementary_File_S2_ValidationAudit_Version2.xlsx` | Locked validation-audit workbook | `supplements/Supplementary_File_S2_ValidationAudit_Version2_sanitized.xlsx` | Exact workbook content copied under the public release filename |
| `Supplementary_File_S3_Audit80_ActionLog_Version2.csv` | Locked audit action log | `supplements/Supplementary_File_S3_Audit80_ActionLog_Version2.csv` | Exact copy |
| `Supplementary_File_S4_PRISMA-ScR_Checklist_Version2.docx` | Locked checklist | `supplements/Supplementary_File_S4_PRISMA-ScR_Checklist_Version2.docx` | Exact copy |
| `Supplementary_File_S5_MissingnessBias_Report_Version2.xlsx` | Locked missingness report | `supplements/Supplementary_File_S5_MissingnessBias_Report_Version2.xlsx` and exported CSV summaries in `data/outputs/reconstructed_data/` | Exact copy plus public CSV exports |
| `Figure_1.png`–`Figure_5.png` | Standalone figure assets | `figures/Figure_1.png`–`figures/Figure_5.png` | Exact copies |
| `Graphical Abstract-Biology-Microalgae_and_obesity_Version 2.png` | Standalone graphical abstract asset | `figures/Graphical_Abstract-Biology-Microalgae_and_obesity_Version2.png` | Exact image content copied under the normalized release filename |
| `FT_Archive_Recovery_1715_patched_v17_afterPMCOfficialResidual2Final_META.zip` | Technical freeze source | `data/canonical/technical_freeze_v17_manifest_public.csv`, `data/canonical/residual_unreadable_ledger_public.csv`, `data/canonical/official_pmc_final_residual_public.csv`, `data/canonical/not_open_access_automatable_public.csv` | Public-safe derivative tables |
| `Bai6_SourceOfTruth_v7_Package.zip` | Report metadata and retrieval-log source | `data/inputs/reports_sought_retrieval_log_public.csv`, `data/inputs/included_study_index_public.csv` | Public-safe derivative tables |
| `Colab_PMCOfficial_Materialize_81_bundle.zip` | Technical provenance source | Reflected in counts and release notes | Not redistributed as a zip |
| `Colab_PMCOfficial_Unresolved5_v15_bundle.zip` | Technical provenance source | Reflected in counts and release notes | Not redistributed as a zip |
