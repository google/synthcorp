# BI Data Catalog and Treasury Dashboard Specification

Simulation state as of 2026-08-12 23:00:00 across 1 `tabCompany` and 3 `tabBank_Account` records.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Reporting copy of bank transactions | `tabBank_Transaction_reporting_replica` (420 rows, 2026-07-31 to 2026-08-11), synced from `tabBank_Transaction`. |
| Nightly replica sync | ETL job `'bi_treasury_replica_sync'`, scheduled daily at 23:00. |
| ETL execution log | `tabEtl_Job_Run` (12 rows, 2026-08-01 to 2026-08-12), recording one row per nightly run. |
| Daily candidate wire view | `view_candidate_wires_for_cash_app_YYYY_MM_DD` (12 views from `2026_08_01` to `2026_08_12`, 35 rows each), isolating prior-day settled bank transactions. |
| Weekly treasury aging pack | `view_weekly_treasury_aging_pack_2026_08_07` (1 row on 2026-08-07, gross amount $2,967,744.51). |

## 2. Metrics & Reconciliation Formulas

- **Replica parity check**: `COUNT(*)` and `SUM(amount)` on `tabBank_Transaction_reporting_replica` must equal `tabBank_Transaction` (420 records, $5,489,032.80 gross amount, $13,069.13 average ticket) and `tabDaily_Cash_Position` (36 records across 3 bank accounts, $5,489,032.80 gross amount, $152,473.13 average).
- **Daily statement import coverage**: `tabBank_Statement_Import` (36 rows, 2026-07-31 to 2026-08-11) requires 3 imports per day (1 per `tabBank_Account`), yielding 35 transactions per daily candidate wire view (420 total rows).
- **Cash application gap**: `tabBank_Transaction_reporting_replica` gross ($5,489,032.80) minus `tabPayment_Entry` gross ($4,932,372.25 across 373 rows, avg $13,223.52). Allocated invoice references in `tabPayment_Entry_Reference` total $2,969,162.00 across 373 rows (avg $7,960.22), with 112 rows logged in `tabCash_Application_Exception` (2026-08-01 to 2026-08-12).
- **Point-in-time Friday snapshot (2026-08-07)**: `tabAR_Aging_Snapshot` holds $5,322,839.80 (50 customers, avg $106,456.80); `tabUnallocated_Cash_Summary` holds $1,718,371.88 (3 bank accounts, avg $572,790.63); `tabCredit_Limit_Alert` holds $564,121.10 (3 rows, avg $188,040.37).

## 3. ETL & View Encodings

| Stored value / Object | Meaning | Counts in BI Treasury Dashboards |
| --- | --- | --- |
| `'bi_treasury_replica_sync'` | Job identifier in `tabEtl_Job_Run` (12 runs, 2026-08-01 to 2026-08-12). | Metadata only |
| `tabBank_Transaction_reporting_replica` | Read-optimized reporting replica (420 rows, $5,489,032.80). | Yes (primary BI source) |
| `tabBank_Transaction` | Operational source table (420 rows, $5,489,032.80). | No (excluded from BI queries) |
| `view_candidate_wires_for_cash_app_2026_08_12` | Latest candidate wire batch (35 rows dated 2026-08-11, $233,685.49, avg $6,676.73). | Yes |

## 4. Reporting Caveats

- **T-1 bank settlement lag**: At 2026-08-12 23:00:00, `tabBank_Transaction_reporting_replica`, `tabBank_Transaction`, and `tabDaily_Cash_Position` contain data through 2026-08-11, whereas `tabPayment_Entry`, `tabDaily_Billing_Summary`, and `tabSales_Invoice` (930 rows, $7,123,400.10) include 2026-08-12 activity.
- **Candidate wire view date offset**: Each `view_candidate_wires_for_cash_app_YYYY_MM_DD` view is named for the cash-application work date (`2026_08_01` to `2026_08_12`) but filters transactions settled one day prior (`2026-07-31` to `2026-08-11`).
- **Audit snapshot alignment**: `tabSales_Invoice_audit_snapshot` (930 rows, $7,123,400.10, 2026-04-03 to 2026-08-12) and `tabAudit_Confirmation` (12 rows on 2026-08-12) reflect full-period billing and must not be joined directly to T-1 bank replica balances without date filtering.