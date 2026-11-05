# BI Data Catalog and Treasury Dashboard Specification

As of `2026-08-16 23:00:00`, the treasury reporting environment tracks 1 company (`tabCompany`) and 3 bank accounts (`tabBank_Account`).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Reporting copy of bank transactions | `tabBank_Transaction_reporting_replica`, an exact read-only clone of `tabBank_Transaction` refreshed nightly at 23:00. |
| `bi_treasury_replica_sync` | Nightly ETL job executing at 23:00 that copies `tabBank_Transaction` into `tabBank_Transaction_reporting_replica`. |
| ETL Execution Log | `tabEtl_Job_Run`, storing 16 job run records between `2026-08-01` and `2026-08-16`. |
| Daily Cash Position | `tabDaily_Cash_Position`, storing 48 account-day records across the 3 bank accounts (`2026-07-31` to `2026-08-15`). |
| Candidate Wires View | Daily views `view_candidate_wires_for_cash_app_2026_08_01` through `view_candidate_wires_for_cash_app_2026_08_16` (35 rows each). |

## 2. Metrics

- **Replica Gross Cash Volume** = `SUM()` of transaction amount in `tabBank_Transaction_reporting_replica`, equaling `$6,614,835.35` across 560 rows (average `$11,812.21`).
- **Replica Parity Check** = Row count and gross amount in `tabBank_Transaction_reporting_replica` (560 rows, `$6,614,835.35`) minus `tabBank_Transaction` (560 rows, `$6,614,835.35`); threshold must equal `0` after the 23:00 `bi_treasury_replica_sync` run.
- **Daily Cash Position Average** = `$6,614,835.35` total in `tabDaily_Cash_Position` ÷ 48 rows = `$137,809.07` per account-day.
- **Payment Allocation Gap** = Gross amount in `tabPayment_Entry` (`$6,029,807.44` across 503 rows) minus `tabPayment_Entry_Reference` (`$3,541,170.08` across 503 rows).

## 3. Treasury Object Encodings

| Stored Object | Meaning | Counts in BI Treasury Dashboards |
| --- | --- | --- |
| `tabBank_Transaction_reporting_replica` | Nightly BI replica (560 rows; `2026-07-31` to `2026-08-15`). | Yes |
| `tabBank_Transaction` | Operational source table (560 rows; `2026-07-31` to `2026-08-15`). | No (OLTP only) |
| `tabEtl_Job_Run` | Execution log for `bi_treasury_replica_sync` (16 rows; `2026-08-01` to `2026-08-16`). | Yes (Data freshness) |
| `tabUnallocated_Cash_Summary` | Weekly unallocated cash snapshot (6 rows; `$4,621,488.91`; `2026-08-07` to `2026-08-14`). | Yes |

## 4. Reporting Caveats

- Always query `tabBank_Transaction_reporting_replica` when an analyst requests the "reporting copy of bank transactions"; never query `tabBank_Transaction` directly for BI dashboards.
- Because bank statements (`tabBank_Statement_Import`, 48 rows) lag by one day, `tabBank_Transaction_reporting_replica` covers `2026-07-31` to `2026-08-15` even after the `2026-08-16 23:00:00` sync, whereas `tabPayment_Entry` (503 rows) and `tabCash_Application_Exception` (153 rows) extend through `2026-08-16`.
- Each daily candidate wire view (e.g., `view_candidate_wires_for_cash_app_2026_08_01`, `$445,198.91`) contains transactions dated the prior calendar day (`2026-07-31`).