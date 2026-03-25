from __future__ import annotations

import pandas as pd

from common import repo_path, xlsx_sheet_to_df

S5_EXPORT_MAP = {
    "Overall": "missingness_overall.csv",
    "By_YearBin": "retrieval_by_year_bin.csv",
    "By_Source": "retrieval_by_preferred_source.csv",
    "By_DOI": "retrieval_by_doi_availability.csv",
    "By_PMID": "retrieval_by_pmid_availability.csv",
    "By_TA_method": "retrieval_by_screening_route.csv",
    "Logistic_OR": "logistic_missingness_or.csv",
}

def main() -> None:
    s5_path = repo_path("supplements", "Supplementary_File_S5_MissingnessBias_Report_Version2.xlsx")
    s2_path = repo_path("supplements", "Supplementary_File_S2_ValidationAudit_Version2_sanitized.xlsx")
    out_dir = repo_path("data", "outputs", "reconstructed_data")
    out_dir.mkdir(parents=True, exist_ok=True)

    for sheet_name, filename in S5_EXPORT_MAP.items():
        df = xlsx_sheet_to_df(s5_path, sheet_name)
        df.to_csv(out_dir / filename, index=False)

    xlsx_sheet_to_df(s2_path, "Summary").to_csv(out_dir / "validation_audit_summary.csv", index=False)
    xlsx_sheet_to_df(s2_path, "RunMeta").to_csv(out_dir / "validation_audit_runmeta.csv", index=False)

    locked_counts = pd.read_csv(repo_path("data", "canonical", "locked_counts_summary.csv"))
    locked_counts.to_csv(out_dir / "locked_counts_summary.csv", index=False)

    manifest = pd.read_csv(repo_path("data", "canonical", "technical_freeze_v17_manifest_public.csv"))
    (
        manifest.groupby("residual_unreadable_bucket", dropna=False)
        .size()
        .reset_index(name="n_reports")
        .to_csv(out_dir / "residual_bucket_summary.csv", index=False)
    )

    official = pd.DataFrame([
        ("official_pmc_route_eligible", int(manifest["official_pmc_route_eligible"].astype("boolean").fillna(False).sum())),
        ("accepted_primary_official_pmc_materialization", int((manifest["official_pmc_primary_materialization_status"] == "accepted").sum())),
        ("accepted_followup_official_pmc_materialization", int((manifest["official_pmc_followup_materialization_status"] == "accepted").sum())),
        ("parked_not_open_access_automatable", int((manifest["residual_unreadable_bucket"] == "parked_not_open_access_automatable").sum())),
        ("official_pmc_final_residual_unresolved", int((manifest["residual_unreadable_bucket"] == "official_pmc_final_residual_unresolved").sum())),
    ], columns=["metric", "value"])
    official.to_csv(out_dir / "official_pmc_freeze_summary.csv", index=False)

    study_characteristics = pd.DataFrame([
        ("population_tier","P1","Human",292),
        ("population_tier","P2","Animal (in vivo)",485),
        ("population_tier","P3","In vitro/ex vivo",59),
        ("mechanistic_tier","M0","No qualifying mechanistic endpoints",582),
        ("mechanistic_tier","M1","Associative marker evidence",108),
        ("mechanistic_tier","M2","Pathway-linked marker evidence with tissue context",146),
        ("mechanistic_tier","M3","Causal perturbation-level evidence",0),
    ], columns=["dimension","code","label","count"])
    study_characteristics.to_csv(out_dir / "study_characteristics_summary.csv", index=False)

if __name__ == "__main__":
    main()
