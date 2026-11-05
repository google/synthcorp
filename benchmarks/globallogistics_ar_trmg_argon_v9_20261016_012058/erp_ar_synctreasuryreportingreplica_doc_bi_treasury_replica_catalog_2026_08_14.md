# BI Data Catalog and Treasury Dashboard Specification

Simulation state as of `2026-08-14 23:00:00`: 1 company (`tabCompany`), 3 bank accounts (`tabBank_Account`), 490 bank transactions (`2026-07-31` to `2026-08-13`), and 14 nightly ETL runs (`2026-08-01` to `2026-08-14`).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Reporting Copy of Bank Transactions | `tabBank_Transaction_reporting_replica` (490 rows); read-only BI mirror of `tabBank_Transaction` refreshed nightly at `23:00`. |
| `bi_treasury_replica_sync` | Nightly ETL job copying `tabBank_Transaction` to `tabBank_Transaction_reporting_replica`, logged in `tabEtl_Job_Run` (14 rows). |
| Statement Import Batch | One row in `tabBank_Statement_Import` (42 rows across 3 bank accounts, `2026-07-31` to `2026-08-13`). |
| Daily Cash Position | `tabDaily_Cash_Position` (42 rows, `2026-07-31` to `2026-08-13`), aggregating daily bank inflows per bank account. |
| Candidate Wire View | Daily staging views `view_candidate_wires_for_cash_app_2026_08_01` through `2026_08_14` (35 rows each), isolating prior-day wires. |

## 2. Metrics & Reconciliation Formulas

- **Replica Parity Check** = `COUNT(*)` and `SUM` of transaction amounts in `tabBank_Transaction_reporting_replica` must equal `tabBank_Transaction` (490 rows, `$6,207,539.61` gross, `$12,668.45` average).
- **Daily Position Average** = `SUM` of gross amount in `tabDaily_Cash_Position` (`$6,207,539.61`) ÷ 42 account-day records = `$147,798.56`.
- **Unapplied Wire Gap** = `tabBank_Transaction_reporting_replica` gross (`$6,207,539.61`) − `tabPayment_Entry` gross (`$5,610,387.16` across 442 rows) = `$597,152.45`.
- **Invoice Allocation Coverage** = `tabPayment_Entry_Reference` gross (`$3,304,422.58` across 442 rows, average `$7,476.07`) ÷ `tabPayment_Entry` gross (`$5,610,387.16`).

## 3. ETL & Table State Encodings

| Stored Object / Value | Meaning | Counts Toward BI Cash Position |
| --- | --- | --- |
| `tabBank_Transaction_reporting_replica` | BI reporting table (490 rows, `$6,207,539.61`). | Yes |
| `tabBank_Transaction` | Operational source table (490 rows, `$6,207,539.61`). | No (OLTP only) |
| `bi_treasury_replica_sync` | Job identifier in `tabEtl_Job_Run` (14 runs, `2026-08-01` to `2026-08-14`). | N/A |
| `tabUnallocated_Cash_Summary` | Weekly unallocated cash rollups (6 rows, `$4,621,488.91`, `2026-08-07` to `2026-08-14`). | No |

## 4. Reporting Caveats

- **T-1 Statement Lag**: At `2026-08-14 23:00:00`, `tabBank_Transaction_reporting_replica` and `tabBank_Statement_Import` hold records only through `2026-08-13`, whereas `tabPayment_Entry` (442 rows) and `tabCash_Application_Exception` (131 rows) include `2026-08-14` activity.
- **Candidate View Date Offset**: Each `view_candidate_wires_for_cash_app_YYYY_MM_DD` view queries transactions dated the previous day (e.g., `view_candidate_wires_for_cash_app_2026_08_01` holds 35 rows from `2026-07-31` totaling `$445,198.91`).
- **Audit Snapshot Cutoff**: `tabSales_Invoice_audit_snapshot` (930 rows, `$7,123,400.10`) stops at `2026-08-12`; live `tabSales_Invoice` has 1,010 rows (`$7,406,038.00`) through `2026-08-14`.