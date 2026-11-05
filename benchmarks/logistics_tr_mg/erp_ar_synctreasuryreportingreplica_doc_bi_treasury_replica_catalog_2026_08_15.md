# BI Data Catalog and Treasury Dashboard Specification

Simulation state at 2026-08-15 23:00:00: 1 company (`tabCompany`), 3 bank accounts (`tabBank_Account`), 45 statement imports (`tabBank_Statement_Import`), and 525 bank transactions totaling $6,425,437.20.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Reporting Copy of Bank Transactions | `tabBank_Transaction_reporting_replica` (525 rows; window 2026-07-31 to 2026-08-14). Read-only BI mirror of `tabBank_Transaction`. |
| Treasury Replica Sync | Nightly ETL job `'bi_treasury_replica_sync'` scheduled at 23:00; truncates and reloads `tabBank_Transaction_reporting_replica` from `tabBank_Transaction`. |
| ETL Execution Log | `tabEtl_Job_Run` (15 rows; window 2026-08-01 to 2026-08-15), recording one execution row per nightly sync run. |
| Daily Cash Position | `tabDaily_Cash_Position` (45 rows; window 2026-07-31 to 2026-08-14), aggregating bank activity across the 3 `tabBank_Account` records. |
| Candidate Wires View | Daily views `view_candidate_wires_for_cash_app_2026_08_01` through `2026_08_15` (35 rows each), staging prior-day bank transactions for cash application. |

## 2. Metrics & Reconciliation Formulas

- **Replica Parity Check** = `COUNT(*)` and Gross Amount in `tabBank_Transaction_reporting_replica` must equal `tabBank_Transaction` (525 rows, $6,425,437.20 gross, $12,238.93 average amount) after the 23:00 run of `'bi_treasury_replica_sync'`.
- **Daily Position Reconciliation** = Gross Amount across `tabDaily_Cash_Position` (45 rows, $142,787.49 average) must equal $6,425,437.20, matching `tabBank_Transaction_reporting_replica`.
- **Unapplied Wire Spread** = Gross Amount in `tabBank_Transaction_reporting_replica` ($6,425,437.20) minus `tabPayment_Entry` (470 rows, $5,816,321.11 gross, $12,375.15 average) equals $609,116.09 in unrecorded bank activity.
- **Invoice Allocation Gap** = `tabPayment_Entry` ($5,816,321.11) minus `tabPayment_Entry_Reference` (470 rows, $3,420,039.10 gross, $7,276.68 average) tracks cash received but not yet matched to `tabSales_Invoice` (1,050 rows, $7,584,225.00).

## 3. ETL & Table Encodings

| Stored Object / Value | Meaning | Counts in BI Treasury Dashboards |
| --- | --- | --- |
| `'bi_treasury_replica_sync'` | Job identifier in `tabEtl_Job_Run` (15 runs, 2026-08-01 to 2026-08-15). | Metadata only |
| `tabBank_Transaction_reporting_replica` | Reporting copy of bank transactions (525 rows, $6,425,437.20). | Yes (Primary BI source) |
| `tabBank_Transaction` | Operational ledger table (525 rows, $6,425,437.20). | No (OLTP only; excluded from BI) |
| `tabUnallocated_Cash_Summary` | Weekly unallocated cash snapshot (6 rows, $4,621,488.91 gross, window 2026-08-07 to 2026-08-14). | Yes (Exception cards) |

## 4. Reporting Caveats

- **T-1 Statement Lag**: At 2026-08-15 23:00:00, `tabBank_Statement_Import`, `tabBank_Transaction`, and `tabBank_Transaction_reporting_replica` cover 2026-07-31 through 2026-08-14, whereas `tabPayment_Entry` (470 rows), `tabCash_Application_Exception` (142 rows), and `tabDaily_Billing_Summary` (45 rows) include 2026-08-15 records.
- **Candidate Wire View Date Offset**: Each `view_candidate_wires_for_cash_app_YYYY_MM_DD` view (35 rows) queries transactions dated one day prior to the view suffix (e.g., `2026_08_01` contains 35 rows from 2026-07-31 totaling $445,198.91; `2026_08_12` contains 35 rows from 2026-08-11 totaling $233,685.49).
- **Weekly Snapshot Cadence**: `tabAR_Aging_Snapshot` (100 rows, $10,447,124.38), `tabCredit_Limit_Alert` (4 rows, $775,290.74), and `view_weekly_treasury_aging_pack_2026_08_07` / `2026_08_14` refresh only on Fridays (2026-08-07 and 2026-08-14), not in the nightly 23:00 sync.