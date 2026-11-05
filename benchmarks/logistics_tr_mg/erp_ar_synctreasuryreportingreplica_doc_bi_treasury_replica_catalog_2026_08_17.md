# BI Data Catalog and Treasury Dashboard Specification

Simulation state as of `2026-08-17 23:00:00`: 595 records in `tabBank_Transaction_reporting_replica` ($6,883,817.43 gross amount, $11,569.44 average ticket) across 3 `tabBank_Account` rows and 17 `tabEtl_Job_Run` logs.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Reporting copy of bank transactions | `tabBank_Transaction_reporting_replica` (595 rows, operational window `2026-07-31` to `2026-08-16`); exact BI mirror of `tabBank_Transaction`. |
| `bi_treasury_replica_sync` | Nightly ETL job scheduled at `23:00` that refreshes `tabBank_Transaction_reporting_replica` from `tabBank_Transaction`. |
| Job execution log | `tabEtl_Job_Run` (17 rows, covering `2026-08-01` to `2026-08-17`), recording one execution row per nightly sync. |
| Statement batch | `tabBank_Statement_Import` (51 rows, `2026-07-31` to `2026-08-16`), representing 17 daily bank statement loads across 3 bank accounts. |
| Candidate wire view | Dated daily views `view_candidate_wires_for_cash_app_2026_08_01` through `view_candidate_wires_for_cash_app_2026_08_17` (35 rows each), isolating prior-day bank transactions for cash application. |

## 2. Metrics & Reconciliation Formulas

- **Replica Gross Parity** = `SUM(amount)` in `tabBank_Transaction_reporting_replica` MUST equal `SUM(amount)` in `tabBank_Transaction` ($6,883,817.43 across 595 rows; average $11,569.44) and `SUM(amount)` in `tabDaily_Cash_Position` ($6,883,817.43 across 51 rows; average $134,976.81).
- **Daily Account Ingestion Volume** = 35 transactions per day (`595 rows ÷ 17 days`), matching the exact row count of each daily `view_candidate_wires_for_cash_app_*` view.
- **Unmatched Bank Transaction Gap** = `COUNT(*)` in `tabBank_Transaction_reporting_replica` (595) minus `COUNT(*)` in `tabPayment_Entry` (535 rows, $6,249,889.09 gross) = 60 bank transactions ($633,928.34 gross difference).
- **Invoice Allocation Delta** = `SUM(amount)` in `tabPayment_Entry` ($6,249,889.09) minus `SUM(amount)` in `tabPayment_Entry_Reference` (535 rows, $3,686,405.11 gross, average $6,890.48) = $2,563,483.98 unallocated payment value.

## 3. ETL & Table State Encodings

| Stored Object / Value | Meaning | Counts toward BI Cash Position |
| --- | --- | --- |
| `tabBank_Transaction_reporting_replica` | Read-only BI reporting replica (595 rows, `2026-07-31`..`2026-08-16`). | Yes |
| `tabBank_Transaction` | Operational source table (595 rows, `2026-07-31`..`2026-08-16`). | No (OLTP only) |
| `bi_treasury_replica_sync` | ETL job identifier stored in `tabEtl_Job_Run` (17 runs at `23:00`). | Metadata only |
| `tabCash_Application_Exception` | Exception queue (161 rows, `2026-08-01`..`2026-08-17`). | No |

## 4. Reporting Caveats

- **T-1 Settlement Lag**: At `2026-08-17 23:00:00`, `tabEtl_Job_Run`, `tabPayment_Entry`, and `tabDaily_Billing_Summary` include `2026-08-17` activity, whereas `tabBank_Transaction_reporting_replica`, `tabBank_Statement_Import`, and `tabDaily_Cash_Position` end at `2026-08-16`.
- **Candidate Wire View Date Offset**: Each `view_candidate_wires_for_cash_app_YYYY_MM_DD` view queries transactions dated one day prior (e.g., `view_candidate_wires_for_cash_app_2026_08_01` contains 35 rows from `2026-07-31` totaling $445,198.91).
- **Weekly Snapshot Cadence**: `tabAR_Aging_Snapshot` (100 rows, $10,447,124.38) and `tabUnallocated_Cash_Summary` (6 rows, $4,621,488.91) only populate on Fridays (`2026-08-07` and `2026-08-14`); do not join them to daily replica dates without date-scoping.