# BI Data Catalog and Treasury Dashboard Specification

As of 2026-08-06 23:00:00, treasury analytics track 1 company (`tabCompany`), 3 bank accounts (`tabBank_Account`), and 210 bank transactions (`tabBank_Transaction`, 2026-07-31 to 2026-08-05).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Reporting copy of bank transactions | `tabBank_Transaction_reporting_replica` (210 rows, 2026-07-31 to 2026-08-05), mirroring `tabBank_Transaction` for BI queries. |
| `bi_treasury_replica_sync` | Nightly ETL job executing at 23:00 to refresh `tabBank_Transaction_reporting_replica`. |
| ETL Execution Log | `tabEtl_Job_Run` (6 rows, 2026-08-01 to 2026-08-06), recording nightly runs of `bi_treasury_replica_sync`. |
| Candidate Wires View | Daily views `view_candidate_wires_for_cash_app_2026_08_01` through `2026_08_06` (35 rows each). |

## 2. Metrics & Reconciliation Formulas

- **Replica Gross Volume** = Total amount across `tabBank_Transaction_reporting_replica` is $3,112,078.66 across 210 transactions (average $14,819.42), matching `tabBank_Transaction` and `tabDaily_Cash_Position` (18 rows, average $172,893.26).
- **Unapplied Bank Cash** = `tabBank_Transaction_reporting_replica` gross ($3,112,078.66) minus `tabPayment_Entry` gross ($2,612,921.63 across 177 rows, average $14,762.27) = $499,157.03.
- **Unallocated Payment Balance** = `tabPayment_Entry` gross ($2,612,921.63) minus `tabPayment_Entry_Reference` allocated gross ($1,586,647.14 across 177 rows, average $8,964.11) = $1,026,274.49.
- **Invoiced Revenue Baseline** = $6,218,056.70 across 690 `tabSales_Invoice` rows (average $9,011.68) and 1,606 `tabSales_Invoice_Item` rows (average $3,871.77) from 2026-04-03 to 2026-08-06.

## 3. Treasury Object Encodings

| Stored Object / Identifier | Meaning | Counts toward BI Treasury Replica |
| --- | --- | --- |
| `tabBank_Transaction_reporting_replica` | BI reporting table (210 rows, $3,112,078.66) | Yes |
| `bi_treasury_replica_sync` | ETL job identifier in `tabEtl_Job_Run` (6 runs logged) | Yes |
| `tabCash_Application_Exception` | Exception queue (56 rows, 2026-08-01 to 2026-08-06) | No |
| `tabAR_Aging_Snapshot` | AR aging table (0 rows) | No |
| `tabCredit_Limit_Alert` | Credit alert table (0 rows) | No |
| `tabUnallocated_Cash_Summary` | Unallocated summary table (0 rows) | No |

## 4. Reporting Caveats

- **Statement Lag**: `tabBank_Statement_Import` (18 rows), `tabBank_Transaction`, and `tabBank_Transaction_reporting_replica` cover 2026-07-31 to 2026-08-05. Activity on 2026-08-06 appears in `tabPayment_Entry`, `tabDaily_Billing_Summary` (18 rows), and `tabEtl_Job_Run`, but not yet in bank tables.
- **Empty Summary Tables**: `tabAR_Aging_Snapshot`, `tabCredit_Limit_Alert`, and `tabUnallocated_Cash_Summary` have 0 rows; compute unallocated cash directly from `tabBank_Transaction_reporting_replica` and `tabPayment_Entry`.
- **Candidate Wire Snapshot**: `view_candidate_wires_for_cash_app_2026_08_01` (35 rows, $445,198.91 total, $12,719.97 average) contains strictly 2026-07-31 transactions.