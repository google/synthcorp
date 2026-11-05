# BI Data Catalog and Treasury Dashboard Specification

As of `2026-08-09 23:00:00`, the treasury reporting environment tracks 1 company (`tabCompany`) and 3 bank accounts (`tabBank_Account`).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Reporting copy of bank transactions | `tabBank_Transaction_reporting_replica`, an exact read-replica of `tabBank_Transaction` used by BI dashboards to avoid locking operational tables. |
| `bi_treasury_replica_sync` | Nightly ETL job executing at `23:00` that truncates and reloads `tabBank_Transaction_reporting_replica` from `tabBank_Transaction`. |
| Job execution log | `tabEtl_Job_Run`, which records one row per nightly execution of `bi_treasury_replica_sync` (9 rows from `2026-08-01` to `2026-08-09`). |
| Candidate wire view | Daily views (`view_candidate_wires_for_cash_app_2026_08_01` through `view_candidate_wires_for_cash_app_2026_08_09`), each holding 35 rows of transactions staged for cash application. |

## 2. Metrics & Reconciliation Formulas

- **Replica Volume Parity** = `COUNT(*)` on `tabBank_Transaction_reporting_replica` must equal `COUNT(*)` on `tabBank_Transaction` (315 rows each as of `2026-08-09 23:00:00`).
- **Replica Amount Parity** = Gross amount on `tabBank_Transaction_reporting_replica` must equal `tabBank_Transaction` and `tabDaily_Cash_Position` ($4,475,135.79 across 315 transactions; average transaction amount $14,206.78).
- **Daily Cash Position Average** = $4,475,135.79 ÷ 27 rows in `tabDaily_Cash_Position` (covering 3 bank accounts across 9 import days from `2026-07-31` to `2026-08-08`) = $165,745.77 per account-day.
- **Unapplied Wire Ratio** = `tabUnallocated_Cash_Summary` gross amount ($1,718,371.88 across 3 rows on `2026-08-07`, average $572,790.63) ÷ `tabBank_Transaction_reporting_replica` gross amount ($4,475,135.79).

## 3. ETL & Table State Encodings

| Object / Stored Identifier | Operational Window | Volume & Value | Counts in BI Treasury Dashboards |
| --- | --- | --- | --- |
| `tabBank_Transaction_reporting_replica` | `2026-07-31` .. `2026-08-08` | 315 rows / $4,475,135.79 | Yes (Primary BI source) |
| `tabBank_Transaction` | `2026-07-31` .. `2026-08-08` | 315 rows / $4,475,135.79 | No (OLTP source only) |
| `bi_treasury_replica_sync` in `tabEtl_Job_Run` | `2026-08-01` .. `2026-08-09` | 9 runs (at `23:00` nightly) | Metadata / freshness check |
| `tabBank_Statement_Import` | `2026-07-31` .. `2026-08-08` | 27 rows (3 accounts × 9 days) | No |

## 4. Reporting Caveats

- **T-1 Statement Lag**: Although `bi_treasury_replica_sync` runs through `2026-08-09` (`tabEtl_Job_Run` latest record `2026-08-09`), bank statement imports (`tabBank_Statement_Import`), `tabBank_Transaction`, and `tabBank_Transaction_reporting_replica` only contain transactions dated `2026-07-31` through `2026-08-08`.
- **Same-Day Subledger Activity**: `tabPayment_Entry` (278 rows, $3,965,551.90), `tabPayment_Entry_Reference` (278 rows, $2,466,530.22), and `tabCash_Application_Exception` (82 rows) include activity up to `2026-08-09` and will not reconcile by date with `tabBank_Transaction_reporting_replica` on `2026-08-09`.
- **Point-in-Time Friday Snapshots**: `tabAR_Aging_Snapshot` (50 rows, $5,322,839.80), `tabUnallocated_Cash_Summary` (3 rows, $1,718,371.88), `tabCredit_Limit_Alert` (3 rows, $564,121.10), and `view_weekly_treasury_aging_pack_2026_08_07` (1 row) are frozen as of `2026-08-07`.