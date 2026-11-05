# BI Data Catalog and Treasury Dashboard Specification

System state at `2026-08-04 23:00:00`: 1 company (`tabCompany`), 3 bank accounts (`tabBank_Account`), 140 bank transactions (`2026-07-31` to `2026-08-03`) totaling $2,139,084.54, and 4 ETL job execution logs (`2026-08-01` to `2026-08-04`).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Reporting copy of bank transactions | `tabBank_Transaction_reporting_replica`, the read-only BI table mirroring `tabBank_Transaction` (140 rows). |
| `bi_treasury_replica_sync` | Nightly ETL job executing at `23:00` to refresh `tabBank_Transaction_reporting_replica` from `tabBank_Transaction`. |
| ETL Execution Log | `tabEtl_Job_Run` (4 rows, `2026-08-01` to `2026-08-04`), recording nightly runs of `bi_treasury_replica_sync`. |
| Daily Cash Position | `tabDaily_Cash_Position` (12 rows, 3 bank accounts across 4 days), aggregating daily transaction totals ($178,257.05 average). |
| Candidate Wires View | Daily views (`view_candidate_wires_for_cash_app_2026_08_01` through `_08_04`, 35 rows each) isolating `2026-07-31` wires ($445,198.91 total). |

## 2. Metrics & Reconciliation Rules

- **Replica Parity Check** = `COUNT(*)` and `SUM` of transaction amounts in `tabBank_Transaction_reporting_replica` must equal `tabBank_Transaction` (140 rows, $2,139,084.54 gross amount, $15,279.18 average) and `tabDaily_Cash_Position` ($2,139,084.54 across 12 rows).
- **Unapplied Bank Cash** = Gross amount in `tabBank_Transaction_reporting_replica` ($2,139,084.54) minus gross amount in `tabPayment_Entry` ($1,748,850.52 across 114 rows) = $390,234.02.
- **Unallocated Payment Balance** = Gross amount in `tabPayment_Entry` ($1,748,850.52, average $15,340.79) minus invoice allocations in `tabPayment_Entry_Reference` ($1,103,204.62 across 114 rows, average $9,677.23) = $645,645.90.

## 3. Treasury & BI Table Catalog

| Stored Object | Window | Rows | Gross Amount | Counts in BI Treasury |
| --- | --- | --- | --- | --- |
| `tabBank_Transaction_reporting_replica` | `2026-07-31`..`2026-08-03` | 140 | $2,139,084.54 | Yes (Primary BI source) |
| `tabBank_Transaction` | `2026-07-31`..`2026-08-03` | 140 | $2,139,084.54 | No (OLTP source only) |
| `tabDaily_Cash_Position` | `2026-07-31`..`2026-08-03` | 12 | $2,139,084.54 | Yes |
| `tabPayment_Entry` | `2026-08-01`..`2026-08-04` | 114 | $1,748,850.52 | Yes |
| `tabUnallocated_Cash_Summary` | N/A | 0 | $0.00 | No (Unpopulated) |

## 4. Reporting Caveats

- Always query `tabBank_Transaction_reporting_replica` for BI dashboards regarding the reporting copy of bank transactions; do not query `tabBank_Transaction` directly.
- Statement imports (`tabBank_Statement_Import`, 12 rows) and replica transactions end on `2026-08-03` (T-1 lag), whereas `tabPayment_Entry` (114 rows), `tabCash_Application_Exception` (35 rows), `tabDaily_Billing_Summary` (12 rows), and `tabEtl_Job_Run` (4 rows) include `2026-08-04`.
- `tabAR_Aging_Snapshot`, `tabCredit_Limit_Alert`, and `tabUnallocated_Cash_Summary` contain 0 rows; derive unallocated cash directly from `tabPayment_Entry` and `tabPayment_Entry_Reference`.