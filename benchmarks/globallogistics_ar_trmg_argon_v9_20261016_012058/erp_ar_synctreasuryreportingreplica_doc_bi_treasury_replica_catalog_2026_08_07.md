# BI Data Catalog and Treasury Dashboard Specification

As of simulation timestamp `2026-08-07 23:00:00`, the treasury reporting environment tracks 3 bank accounts (`tabBank_Account`) for 1 company (`tabCompany`) across 245 bank transactions totaling $3,566,740.49 (`2026-07-31` to `2026-08-06`).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Reporting Copy of Bank Transactions | `tabBank_Transaction_reporting_replica` (245 rows, $3,566,740.49 gross amount, $14,558.12 average ticket); mirrors `tabBank_Transaction` for BI queries. |
| `bi_treasury_replica_sync` | Nightly ETL job executing at 23:00 that refreshes `tabBank_Transaction_reporting_replica` from `tabBank_Transaction`. |
| ETL Execution Log | `tabEtl_Job_Run` (7 rows, `2026-08-01` to `2026-08-07`); records nightly `bi_treasury_replica_sync` runs. |
| Daily Cash Position | `tabDaily_Cash_Position` (21 rows, `2026-07-31` to `2026-08-06`); aggregates bank transactions by account and date ($169,844.79 average). |
| Candidate Wires View | Daily views `view_candidate_wires_for_cash_app_2026_08_01` through `2026_08_07` (35 rows each). |

## 2. Metrics & Thresholds

- **Replica Parity Variance** = `SUM(tabBank_Transaction) - SUM(tabBank_Transaction_reporting_replica)`. Must equal $0.00 after the 23:00 `bi_treasury_replica_sync` run (both currently 245 rows and $3,566,740.49).
- **Cash Position Reconciliation** = `SUM(tabDaily_Cash_Position)` across 3 `tabBank_Account` rows over 7 days (21 rows) equals `SUM(tabBank_Transaction_reporting_replica)` ($3,566,740.49).
- **Unallocated Cash Balance** = `SUM(tabBank_Transaction_reporting_replica)` ($3,566,740.49) − `SUM(tabPayment_Entry_Reference)` (212 rows, $1,848,368.61) = `SUM(tabUnallocated_Cash_Summary)` (3 rows, $1,718,371.88, average $572,790.63).
- **Unlinked Payment Spread** = `SUM(tabPayment_Entry)` (212 rows, $3,021,324.70) − `SUM(tabPayment_Entry_Reference)` ($1,848,368.61) = $1,172,956.09 across 65 `tabCash_Application_Exception` rows (`2026-08-01` to `2026-08-07`).

## 3. ETL & View Encodings

| Stored Object / Identifier | Meaning | Counts in BI Dashboard |
| --- | --- | --- |
| `tabBank_Transaction_reporting_replica` | Read-only BI replica (245 rows, `2026-07-31` to `2026-08-06`). | Yes |
| `tabBank_Transaction` | Operational source table (245 rows, `2026-07-31` to `2026-08-06`). | No (OLTP only) |
| `bi_treasury_replica_sync` | Job identifier in `tabEtl_Job_Run` (7 runs logged `2026-08-01` to `2026-08-07`). | Metadata only |
| `view_weekly_treasury_aging_pack_2026_08_07` | Consolidated weekly aging view (1 row). | Yes |

## 4. Reporting Caveats

- **Statement Import Lag**: `tabBank_Statement_Import` (21 rows), `tabBank_Transaction`, and `tabBank_Transaction_reporting_replica` only cover `2026-07-31` through `2026-08-06`, whereas `tabPayment_Entry` (212 rows), `tabDaily_Billing_Summary` (21 rows), and `tabEtl_Job_Run` (7 rows) extend through `2026-08-07`.
- **Snapshot Pinning**: `tabAR_Aging_Snapshot` (50 rows, $5,322,839.80), `tabCredit_Limit_Alert` (3 rows, $564,121.10), and `tabUnallocated_Cash_Summary` (3 rows, $1,718,371.88) are point-in-time snapshots dated `2026-08-07`.
- **Candidate Wire View Window**: `view_candidate_wires_for_cash_app_2026_08_01` contains 35 rows totaling $445,198.91 (average $12,719.97) with transaction dates pinned to `2026-07-31`.