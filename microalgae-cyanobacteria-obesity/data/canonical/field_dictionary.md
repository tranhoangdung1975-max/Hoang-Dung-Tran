# Field dictionary

| Dataset | Field | Type | Description |
|---|---|---|---|
| `reports_sought_retrieval_log_public` | `screen_id` | string | Report-level screen identifier |
| `reports_sought_retrieval_log_public` | `work_id` | string | Upstream work identifier |
| `reports_sought_retrieval_log_public` | `doi` | string | Normalized DOI when available |
| `reports_sought_retrieval_log_public` | `pmid` | string | PMID when available |
| `reports_sought_retrieval_log_public` | `title` | string | Report title |
| `reports_sought_retrieval_log_public` | `year` | integer | Publication year |
| `reports_sought_retrieval_log_public` | `first_author` | string | First-author string as recorded upstream |
| `reports_sought_retrieval_log_public` | `preferred_source` | string | Preferred bibliographic source used for retrieval routing |
| `reports_sought_retrieval_log_public` | `screening_route` | string | Semi-automated title/abstract screening route used for the report |
| `reports_sought_retrieval_log_public` | `year_bin` | string | Year bin used in the missingness summaries |
| `reports_sought_retrieval_log_public` | `doi_available` | boolean | Whether a DOI was available |
| `reports_sought_retrieval_log_public` | `pmid_available` | boolean | Whether a PMID was available |
| `reports_sought_retrieval_log_public` | `retrieval_status` | string | Retrieved or not_retrieved at full-text stage |
| `reports_sought_retrieval_log_public` | `retrieval_method` | string | Public-safe retrieval route label when retrieved |
| `included_study_index_public` | `study_id` | string | Included-study identifier |
| `included_study_index_public` | `doi` | string | DOI when available |
| `included_study_index_public` | `title` | string | Included-study title |
| `included_study_index_public` | `retrieval_status` | string | Retrieval status for the indexed study |
| `included_study_index_public` | `retrieval_method` | string | Public-safe retrieval route label |
| `technical_freeze_v17_manifest_public` | `screen_id` | string | Report-level screen identifier |
| `technical_freeze_v17_manifest_public` | `doi` | string | Normalized DOI when available |
| `technical_freeze_v17_manifest_public` | `pmid` | string | PMID when available |
| `technical_freeze_v17_manifest_public` | `pmcid` | string | PMCID when available |
| `technical_freeze_v17_manifest_public` | `title` | string | Report title |
| `technical_freeze_v17_manifest_public` | `year` | integer | Publication year |
| `technical_freeze_v17_manifest_public` | `first_author` | string | First-author string as recorded upstream |
| `technical_freeze_v17_manifest_public` | `eligibility_decision` | string | Include, exclude, or unclear at full text |
| `technical_freeze_v17_manifest_public` | `retrieval_status` | string | Retrieved status for manifest rows |
| `technical_freeze_v17_manifest_public` | `full_text_exclusion_code` | string | Structured exclusion code when excluded |
| `technical_freeze_v17_manifest_public` | `payload_readability` | string | Readability classification at the technical freeze |
| `technical_freeze_v17_manifest_public` | `source_materialization_class` | string | Public-safe description of the matched source materialization class |
| `technical_freeze_v17_manifest_public` | `official_pmc_route_class` | string | Public-safe official PMC route class |
| `technical_freeze_v17_manifest_public` | `official_pmc_route_eligible` | boolean | Whether the report was eligible for the official PMC route |
| `technical_freeze_v17_manifest_public` | `official_pmc_primary_materialization_status` | string | Status in the primary official PMC materialization pass |
| `technical_freeze_v17_manifest_public` | `official_pmc_followup_materialization_status` | string | Status in the follow-up official PMC materialization pass |
| `technical_freeze_v17_manifest_public` | `final_official_pmc_routes_attempted` | string | Route set attempted in the final official PMC check |
| `technical_freeze_v17_manifest_public` | `final_official_pmc_payload_accepted` | boolean | Whether a final official PMC payload was accepted |
| `technical_freeze_v17_manifest_public` | `final_official_pmc_decision` | string | Final official PMC decision carried into the freeze |
| `technical_freeze_v17_manifest_public` | `residual_unreadable_flag` | boolean | Whether the report remained in the final residual unreadable set |
| `technical_freeze_v17_manifest_public` | `residual_unreadable_bucket` | string | Public release residual status bucket |
