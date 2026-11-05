# BI Data Catalog and Treasury Dashboard Specification

As of 2026-08-05 23:00:00, the treasury environment tracks 1 company (`tabCompany`) across 3 bank accounts (`tabBank_Account`) and 15 statement imports (`tabBank_Statement_Import`).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Reporting copy of bank transactions | `tabBank_Transaction_reporting_replica`, the BI query target mirroring `tabBank_Transaction` (175 rows). |
| `bi_treasury_replica_sync` | Nightly ETL job refreshing `tabBank_Transaction_reporting_replica` at 23:00. |
| ETL Execution Log | `tabEtl_Job_Run`, storing run history for `bi_treasury_replica_sync` (5 rows, 2026-08-01 to 2026-08-05). |
| Candidate Wires View | Daily views (`view_candidate_wires_for_cash_app_2026_08_01` through `05`), each holding 35 rows. |

## 2. Metrics & Reconciliation Formulas

- **Replica Parity Check** = COUNT(*) and SUM(amount) on `tabBank_Transaction_reporting_replica` must equal `tabBank_Transaction` (175 records, $2,715,419.96 total, $15,516.69 average) and match `tabDaily_Cash_Position` (15 rows, $2,715,419.96 total, $181,028.00 average).
- **Unapplied Bank Cash** = SUM(amount) in `tabBank_Transaction_reporting_replica` ($2,715,419.96) minus SUM(amount) in `tabPayment_Entry` (144 rows, $2,267,846.82, average $15,748.94) = $447,573.14.
- **Unallocated Payment Balance** = SUM(amount) in `tabPayment_Entry` ($2,267,846.82) minus SUM(amount) in `tabPayment_Entry_Reference` (144 rows, $1,393,974.24, average $9,680.38) = $873,872.58.
- **Candidate Wire Pool (2026-08-01)** = `view_candidate_wires_for_cash_app_2026_08_01` totals $445,198.91 across 35 transactions (average $12,719.97, window 2026-07-31 to 2026-07-31).

## 3. Treasury & AR Table Catalog

| Stored Object | Meaning | Row Count & Window | Counts in BI |
| --- | --- | --- | --- |
| `tabBank_Transaction_reporting_replica` | Reporting copy of bank transactions | 175 rows (2026-07-31..2026-08-04) | Yes |
| `tabBank_Transaction` | Production bank ledger | 175 rows (2026-07-31..2026-08-04) | No (use replica) |
| `tabEtl_Job_Run` | ETL execution logs | 5 rows (2026-08-01..2026-08-05) | Yes (audit) |
| `tabCash_Application_Exception` | Unmatched cash exceptions | 45 rows (2026-08-01..2026-08-05) | Yes |
| `tabDaily_Billing_Summary` | Aggregated daily billing | 15 rows (2026-08-01..2026-08-05) | Yes |

## 4. Reporting Caveats

- **Statement Import Lag**: `tabBank_Transaction_reporting_replica`, `tabBank_Statement_Import`, and `tabDaily_Cash_Position` end on 2026-08-04, whereas `tabPayment_Entry`, `tabSales_Invoice` (650 rows, $6,036,730.20), and `tabEtl_Job_Run` extend through 2026-08-05.
- **Unpopulated Snapshot Tables**: `tabAR_Aging_Snapshot`, `tabCredit_Limit_Alert`, and `tabUnallocated_Cash_Summary` contain 0 rows; do not join them in dashboard queries.
- **Direct Query Restriction**: Always query `tabBank_Transaction_reporting_replica` instead of `tabBank_Transaction` for BI reporting.