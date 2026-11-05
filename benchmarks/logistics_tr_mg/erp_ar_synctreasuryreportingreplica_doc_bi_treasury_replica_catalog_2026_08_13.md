# BI Data Catalog and Treasury Dashboard Specification

As of simulation timestamp `2026-08-13 23:00:00`, the treasury reporting environment tracks 1 company across 3 bank accounts (`tabBank_Account`), 455 bank transactions (`2026-07-31` to `2026-08-12`), and 13 ETL job runs (`2026-08-01` to `2026-08-13`).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Reporting Copy of Bank Transactions | `tabBank_Transaction_reporting_replica`, an exact BI replica of `tabBank_Transaction` refreshed nightly at 23:00. |
| `bi_treasury_replica_sync` | The automated nightly ETL job that populates `tabBank_Transaction_reporting_replica` at 23:00 and logs execution to `tabEtl_Job_Run`. |
| Daily Cash Position | `tabDaily_Cash_Position` (39 rows across 3 bank accounts, `2026-07-31` to `2026-08-12`), aggregating bank transaction volume by account and day. |
| Candidate Wires View | Daily views `view_candidate_wires_for_cash_app_YYYY_MM_DD` (`2026_08_01` through `2026_08_13`, 35 rows each) holding prior-day bank transactions for cash application. |

## 2. Metrics & Reconciliation Formulas

- **Replica Parity Check** = `COUNT(*)` and `SUM` of transaction amounts in `tabBank_Transaction_reporting_replica` must equal `tabBank_Transaction` (455 rows, gross amount $5,859,677.31, average ticket $12,878.41) and `tabDaily_Cash_Position` ($5,859,677.31 across 39 rows, average $150,248.14).
- **ETL Execution Cadence** = `COUNT(*)` from `tabEtl_Job_Run` must equal 13 rows (1 nightly run at 23:00 per day from `2026-08-01` to `2026-08-13`).
- **Unallocated Cash Rate** = `tabUnallocated_Cash_Summary` gross amount ($1,718,371.88 across 3 rows on `2026-08-07`, average $572,790.63) vs. `tabPayment_Entry` ($5,249,059.97 across 402 rows) and `tabPayment_Entry_Reference` ($3,189,061.41 across 402 rows).

## 3. ETL & Object Encodings

| Stored Object / Identifier | Meaning | Counts toward BI Treasury Totals |
| --- | --- | --- |
| `tabBank_Transaction_reporting_replica` | Nightly BI reporting table (455 rows, $5,859,677.31). | Yes (Primary BI source) |
| `tabBank_Transaction` | Operational source table (455 rows, $5,859,677.31). | No (OLTP only; do not query in BI) |
| `bi_treasury_replica_sync` | Job identifier logged in `tabEtl_Job_Run` (13 rows). | No (Metadata log) |
| `tabBank_Statement_Import` | Statement import batches (39 rows, `2026-07-31` to `2026-08-12`). | No (Staging metadata) |

## 4. Reporting Caveats

- **T-1 Statement Lag**: `tabBank_Transaction_reporting_replica`, `tabBank_Transaction`, and `tabBank_Statement_Import` only contain records through `2026-08-12`, whereas `tabPayment_Entry` (402 rows), `tabCash_Application_Exception` (125 rows), and `tabDaily_Billing_Summary` (39 rows) include `2026-08-13` activity.
- **View Date Offset**: Each `view_candidate_wires_for_cash_app_YYYY_MM_DD` view queries transactions dated one day prior to the view suffix (e.g., `view_candidate_wires_for_cash_app_2026_08_01` has 35 rows dated `2026-07-31` totaling $445,198.91; `2026_08_12` has 35 rows dated `2026-08-11` totaling $233,685.49).
- **Point-in-Time Snapshots**: `tabAR_Aging_Snapshot` (50 rows, $5,322,839.80), `tabCredit_Limit_Alert` (3 rows, $564,121.10), and `view_weekly_treasury_aging_pack_2026_08_07` (1 row, $2,967,744.51) are static as of `2026-08-07`.