# BI Data Catalog and Treasury Dashboard Specification

Simulation state as of 2026-08-01 23:00:00: 35 bank transactions ($445,198.91 total), 27 payment entries ($345,323.63), and 490 sales invoices ($5,434,554.90) across 1 company, 3 bank accounts, and 50 customers.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Reporting copy of bank transactions | `tabBank_Transaction_reporting_replica` (35 rows, $445,198.91 total, $12,719.97 average). |
| Production bank transactions | `tabBank_Transaction` (35 rows, operational window 2026-07-31 to 2026-07-31). |
| Treasury sync job | ETL job `'bi_treasury_replica_sync'`, scheduled nightly at 23:00 to refresh `tabBank_Transaction_reporting_replica`. |
| ETL execution log | `tabEtl_Job_Run` (1 row, recorded on 2026-08-01). |
| Candidate wires view | `view_candidate_wires_for_cash_app_2026_08_01` (35 rows, $445,198.91 total, window 2026-07-31). |
| Unapplied wire exception | `tabCash_Application_Exception` row (8 rows posted on 2026-08-01). |

## 2. Metrics & Reconciliation Formulas

- **Replica Sync Parity** = `COUNT(*)` and `SUM` of transaction amount in `tabBank_Transaction_reporting_replica` (35 rows, $445,198.91) minus `tabBank_Transaction` (35 rows, $445,198.91). Threshold: 0 variance after the 23:00 run of `'bi_treasury_replica_sync'`.
- **Daily Cash Position Average** = Total cash across `tabDaily_Cash_Position` ($445,198.91) ÷ `tabBank_Account` count (3 rows) = $148,399.64 per account for 2026-07-31.
- **Cash Application Coverage** = `tabPayment_Entry` volume (27 executed transactions, $345,323.63 total, $12,789.76 average on 2026-08-01) + `tabCash_Application_Exception` volume (8 rows on 2026-08-01) = 35 bank transactions.
- **Unallocated Payment Remainder** = `tabPayment_Entry` gross amount ($345,323.63) − `tabPayment_Entry_Reference` allocated amount (27 rows, $227,913.76 total, $8,441.25 average) = $117,409.87.

## 3. ETL & Table Encodings

| Stored identifier | Meaning | Counts toward BI Treasury Dashboard |
| --- | --- | --- |
| `bi_treasury_replica_sync` | Nightly 23:00 ETL job logged in `tabEtl_Job_Run` (1 run on 2026-08-01). | Yes (metadata) |
| `tabBank_Transaction_reporting_replica` | Read-only BI replica (35 rows, $445,198.91). | Yes |
| `tabBank_Transaction` | OLTP source table (35 rows, $445,198.91). | No (query replica instead) |
| `tabDaily_Billing_Summary` | Billing aggregate (3 rows on 2026-08-01). | No (AR billing only) |

## 4. Reporting Caveats

- Always query `tabBank_Transaction_reporting_replica` for BI dashboards regarding the 'reporting copy of bank transactions'; never query `tabBank_Transaction` directly.
- `tabBank_Statement_Import` (3 rows), `tabBank_Transaction_reporting_replica` (35 rows), and `tabDaily_Cash_Position` (3 rows) reflect bank activity on 2026-07-31, whereas `tabPayment_Entry` (27 rows), `tabCash_Application_Exception` (8 rows), and `tabEtl_Job_Run` (1 row) are dated 2026-08-01.
- `tabAR_Aging_Snapshot`, `tabCredit_Limit_Alert`, and `tabUnallocated_Cash_Summary` contain 0 rows as of 2026-08-01 23:00:00; derive unallocated cash from `tabPayment_Entry` and `tabPayment_Entry_Reference` instead.
- Sales activity in `tabSales_Invoice` (490 rows, $5,434,554.90, average $11,090.93) and `tabSales_Invoice_Item` (1,051 rows, average $5,170.84) spans 2026-04-03 to 2026-08-01, matching `tabShipment` (490 rows).