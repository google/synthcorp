# BI Data Catalog and Treasury Dashboard Specification

Simulation state as of `2026-08-02 23:00:00`: 1 company (`tabCompany`), 3 bank accounts (`tabBank_Account`), 70 bank transactions (`2026-07-31` to `2026-08-01`), and 2 ETL job runs (`2026-08-01` to `2026-08-02`).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Reporting copy of bank transactions | `tabBank_Transaction_reporting_replica` (70 rows, $937,636.63 total amount); exact BI mirror of `tabBank_Transaction` used by Treasury dashboards to isolate OLTP workloads. |
| `bi_treasury_replica_sync` | Nightly ETL job executing at `23:00` that refreshes `tabBank_Transaction_reporting_replica` from `tabBank_Transaction`. |
| ETL Execution Log | `tabEtl_Job_Run` (2 rows covering `2026-08-01` to `2026-08-02`); tracks execution history and row counts for `bi_treasury_replica_sync`. |
| Candidate Wires View | Date-stamped operational views (`view_candidate_wires_for_cash_app_2026_08_01` and `view_candidate_wires_for_cash_app_2026_08_02`, 35 rows each) staging wires for cash application. |
| Daily Cash Position | `tabDaily_Cash_Position` (6 rows across 3 bank accounts for `2026-07-31` to `2026-08-01`, averaging $156,272.77 per record). |

## 2. Metrics & Validation Rules

- **Replica Parity Check** = `COUNT(*)` and `SUM` of transaction amounts in `tabBank_Transaction_reporting_replica` must equal `tabBank_Transaction` (70 rows, $937,636.63 gross amount, $13,394.81 average ticket) and `tabDaily_Cash_Position` ($937,636.63 total across 6 rows).
- **Unallocated Bank Receipt Gap** = Gross amount in `tabBank_Transaction_reporting_replica` ($937,636.63 across 70 rows) minus `tabPayment_Entry` ($759,792.72 across 57 rows, averaging $13,329.70) = $177,843.91.
- **Invoice Allocation Delta** = Gross amount in `tabPayment_Entry` ($759,792.72 across 57 rows) minus allocated amount in `tabPayment_Entry_Reference` ($454,994.58 across 57 rows, averaging $7,982.36) = $304,798.14 (with 16 open rows in `tabCash_Application_Exception`).

## 3. ETL & Table Catalogue Encodings

| Stored Object / Value | Meaning | Counts in BI Treasury Dashboards |
| --- | --- | --- |
| `tabBank_Transaction_reporting_replica` | Nightly reporting replica (70 rows, `2026-07-31` to `2026-08-01`). | Yes (primary BI fact table) |
| `tabBank_Transaction` | Operational source table (70 rows, `2026-07-31` to `2026-08-01`). | No (OLTP only; excluded from BI queries) |
| `bi_treasury_replica_sync` | Job identifier stored in `tabEtl_Job_Run` (2 runs logged). | Yes (governs dashboard data freshness) |
| `view_candidate_wires_for_cash_app_2026_08_01` | Candidate wires for `2026-07-31` (35 rows, $445,198.91 total, $12,719.97 average). | No (operational cash-app staging) |

## 4. Reporting Caveats

- Always query `tabBank_Transaction_reporting_replica` for BI reporting; querying `tabBank_Transaction` directly violates workload isolation rules.
- `tabBank_Transaction_reporting_replica` only holds settled bank transactions (`2026-07-31` to `2026-08-01` from 6 `tabBank_Statement_Import` batches), whereas `tabPayment_Entry`, `tabCash_Application_Exception`, and `tabDaily_Billing_Summary` (6 rows) extend through `2026-08-02`.
- Summary tables `tabUnallocated_Cash_Summary`, `tabAR_Aging_Snapshot`, and `tabCredit_Limit_Alert` currently contain 0 rows; compute unallocated cash directly from `tabBank_Transaction_reporting_replica` and `tabPayment_Entry`.