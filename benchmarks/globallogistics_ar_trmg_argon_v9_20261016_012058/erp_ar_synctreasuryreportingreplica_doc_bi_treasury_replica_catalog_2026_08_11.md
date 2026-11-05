# BI Data Catalog and Treasury Dashboard Specification

As of 2026-08-11 23:00:00, the treasury reporting replica holds 385 transactions ($5,255,347.31 gross amount) across 3 bank accounts (`tabBank_Account`) for 1 company (`tabCompany`), spanning 2026-07-31 to 2026-08-10.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Reporting copy of bank transactions | `tabBank_Transaction_reporting_replica`; BI query target replacing direct queries against `tabBank_Transaction`. |
| `bi_treasury_replica_sync` | Nightly ETL job executing at 23:00 to mirror `tabBank_Transaction` into `tabBank_Transaction_reporting_replica`. |
| ETL Execution Log | `tabEtl_Job_Run`; records job execution history (11 rows from 2026-08-01 to 2026-08-11). |
| Candidate Wires View | Daily cash application views `view_candidate_wires_for_cash_app_2026_08_01` through `2026_08_11` (35 rows each). |
| Daily Cash Position | `tabDaily_Cash_Position`; 33 rows aggregating bank activity across the 3 bank accounts for 11 days. |

## 2. Metrics & Reconciliation Formulas

- **Replica Parity Check** = `COUNT(*)` and `SUM` of transaction amounts in `tabBank_Transaction_reporting_replica` must equal `tabBank_Transaction` (385 rows, $5,255,347.31 total, $13,650.25 average) and `tabDaily_Cash_Position` ($5,255,347.31 total, $159,252.95 average across 33 rows).
- **Unapplied Wire Buffer** = `SUM` of `tabBank_Transaction_reporting_replica` ($5,255,347.31) minus `SUM` of `tabPayment_Entry` ($4,610,190.49 across 338 rows) = $645,156.82.
- **Unallocated Payment Balance** = `SUM` of `tabPayment_Entry` ($4,610,190.49) minus `SUM` of `tabPayment_Entry_Reference` ($2,835,158.96 across 338 rows).
- **Weekly Unallocated Cash Snapshot** = `tabUnallocated_Cash_Summary` (3 rows on 2026-08-07 totaling $1,718,371.88, average $572,790.63).

## 3. ETL & Table Encodings

| Stored Object / Value | Meaning | Counts in BI Dashboard |
| --- | --- | --- |
| `tabBank_Transaction_reporting_replica` | Read-optimized reporting replica (385 rows). | Yes (Primary source) |
| `tabBank_Transaction` | Operational source table (385 rows). | No (Blocked for BI) |
| `bi_treasury_replica_sync` | Nightly 23:00 sync job logged in `tabEtl_Job_Run` (11 runs). | Metadata only |
| `tabBank_Statement_Import` | Raw statement import batches (33 rows, 2026-07-31 to 2026-08-10). | No |

## 4. Reporting Caveats

- **Statement Lag**: At 2026-08-11 23:00:00, `tabEtl_Job_Run` has logged its 2026-08-11 run, and `tabPayment_Entry` (338 rows), `tabCash_Application_Exception` (104 rows), and `tabSales_Invoice` (890 rows, $6,964,618.00) include 2026-08-11 activity. However, `tabBank_Statement_Import` and `tabBank_Transaction_reporting_replica` only contain records through 2026-08-10.
- **Weekly Point-in-Time Tables**: `tabAR_Aging_Snapshot` (50 rows, $5,322,839.80), `tabCredit_Limit_Alert` (3 rows, $564,121.10), `tabUnallocated_Cash_Summary` (3 rows), and `view_weekly_treasury_aging_pack_2026_08_07` (1 row) are static as of 2026-08-07.
- **Candidate Wire Views**: `view_candidate_wires_for_cash_app_2026_08_01` contains 35 records dated 2026-07-31 totaling $445,198.91 ($12,719.97 average).