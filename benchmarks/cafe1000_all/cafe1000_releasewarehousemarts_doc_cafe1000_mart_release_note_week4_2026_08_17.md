# Mart Release Note Week 4 — Board Pack & Exposures Catalog

## Terminology

| Term | Definition |
| --- | --- |
| Board Pack Monthly | Monthly executive summary published in `rpt_board_pack_monthly` (10 rows, $203,079.25 gross amount). |
| Exposure Metadata | Downstream dashboard, portal, and recon catalog entries registered in `wh_exposures` (5 rows). |
| Model Registry | Active dbt transformations logged in `wh_model_registry` (227 rows). |
| Test Results | Warehouse integrity assertion logs stored in `wh_test_results` (1,135 rows across 2,821 `wh_model_runs`). |

## Bespoke Metric Formulas

- **Board Pack Gross Revenue** = SUM(`gross_revenue`) in `rpt_board_pack_monthly` across 10 records totaling $203,079.25 (average ticket: $20,307.92).
- **Execution Test Density** = COUNT(`test_result_id`) from `wh_test_results` ÷ COUNT(`run_id`) from `wh_model_runs` (1,135 tests evaluated across 2,821 model runs).
- **GL Summary Net Balance** = SUM(`net_amount`) in `fin_mart_gl_summary` (10 rows, $46,337.38 gross value).

## Status and Exposure Encodings

| Stored value | Meaning | Counts |
| --- | --- | --- |
| `rpt_board_pack_monthly` | Published board pack mart (10 records, earliest `2026-08-08`, latest `2026_08_10`). | Yes |
| `wh_exposures` | Exposure registry cataloging 5 downstream targets (exec dashboards, operations portals, recon feeds). | Yes |
| `wh_sources` | Upstream source catalog covering 19 ingested sources. | Yes |
| `wh_snapshots_registry` | Snapshot registry tracking 12 historical dimension tables. | Yes |

## Reporting Caveats

- `rpt_board_pack_monthly` latest record key is stored verbatim as `2026_08_10` (underscore delimited) while earliest is `2026-08-08` (hyphen delimited); parser queries must account for both patterns.
- `wh_exposures` catalogs exactly 5 production endpoints; do not expose or link sandbox schemas (e.g. `sbx_dev_receipts_sample` with 8 rows).
- `fin_mart_store_pnl` contains 40 rows totaling $0.00; do not treat zero balances as ingestion loss.
- Historical data prior to `2026-08-08` resides in source tables (e.g. `franchise_daily_sales_reports` with 192 rows from `2026-08-01` to `2026-08-16`), not in `rpt_board_pack_monthly`.