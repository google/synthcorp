# Data Quality Test Summary & Model Audit Reference

Warehouse simulation timestamp: 2026-08-24 15:00:00. Total executed transactions: 2,662. Auditing 227 models, 5,803 model runs, 2,724 test results, 19 sources, and 12 snapshot registries.

## 1. Terminology

| Term | Definition |
| --- | --- |
| `wh_test_results` | Log of 2,724 executed schema, uniqueness, and referential constraint checks. |
| `wh_backfill_queue` | Pipeline execution queue of 126 backfill tasks spanning 2026-07-18 to 2026-08-21. |
| `pos_sync_errors` | Ingestion failure log capturing 11 edge synchronization dropouts. |
| `wh_snapshots_registry` | Registry tracking 12 SCD historical snapshots across core dimensions and leases. |

## 2. Bespoke Metric Formulas & Validation Thresholds

- **Model Run Pass Ratio** = (COUNT(`wh_model_runs`) − COUNT(`wh_backfill_errors`)) ÷ COUNT(`wh_model_runs`). Evaluates 5,803 runs against 6 errors; reads `wh_model_runs` and `wh_backfill_errors`.
- **Staging Ingestion Yield** = COUNT(`stg_pos_tickets`) ÷ COUNT(`pos_tickets_raw`). Reads 11,488 staged tickets against 16,598 raw tickets (threshold: 1.00; current: 0.692).
- **Tender Fact Capture Yield** = SUM(`fct_tenders.amount`) ÷ SUM(`int_tenders_unified.amount`). Reads $167,564.94 across 12,593 records against $177,125.74 across 13,352 records.
- **Backfill Error Rate** = COUNT(`wh_backfill_errors`) ÷ COUNT(`wh_backfill_queue`). Reads 6 error rows against 126 queue rows (threshold: 0.00; current: 0.048).

## 3. Status Encodings

| Stored value | Meaning | Counts |
| --- | --- | --- |
| `ZREL` | Zero-point member activity tracked in daily release audit views | Yes |

## 4. Reporting Caveats

- Staging coverage gap: `stg_pos_tenders`, `stg_pos_discounts`, and `stg_pos_voids` show 0 rows despite raw tables holding 16,024 tenders, 10,187 discounts, and 321 voids.
- Fact table voids: `fct_payroll_lines`, `fct_store_tasks`, and `fct_franchise_daily_sales` have 0 records; queries requiring these domains must target raw operational logs.
- Backfill debt: 6 failure records in `wh_backfill_errors` logged between 2026-08-16 and 2026-08-21 remain unresolved in `wh_backfill_queue`.
- Legacy POS isolation: 11 sync exceptions reside in `pos_sync_errors`, and 13,551 tickets remain segregated in `bb_tbl_ticket_migrated_bak_20260822`.