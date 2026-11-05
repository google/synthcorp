# BI Data Catalog and Treasury Dashboard Specification

Simulation state as of `2026-08-03 23:00:00`: 105 rows in `tabBank_Transaction_reporting_replica` ($1,563,685.75 total amount, $14,892.25 average amount), covering `2026-07-31` to `2026-08-02`.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Reporting copy of bank transactions | `tabBank_Transaction_reporting_replica`, the BI query target mirroring `tabBank_Transaction` (105 rows). |
| `bi_treasury_replica_sync` | Nightly ETL job executing at `23:00:00` to refresh `tabBank_Transaction_reporting_replica` from `tabBank_Transaction`. |
| ETL Execution Log | `tabEtl_Job_Run` (3 rows, `2026-08-01` to `2026-08-03`), tracking nightly runs of `bi_treasury_replica_sync`. |
| Candidate Wires View | Date-suffixed operational views (`view_candidate_wires_for_cash_app_2026_08_01`, `_02`, `_03`; 35 rows each). |
| Daily Cash Position | `tabDaily_Cash_Position` (9 rows across 3 bank accounts in `tabBank_Account`, `2026-07-31` to `2026-08-02`). |

## 2. Metrics & Reconciliation Formulas

- **Replica Parity Check** = `COUNT(*)` and `SUM` of transaction amounts in `tabBank_Transaction_reporting_replica` (105 rows, $1,563,685.75) minus `tabBank_Transaction` (105 rows, $1,563,685.75); threshold is `0.00` after the `23:00` sync.
- **Cash Position Alignment** = `SUM` of amounts in `tabDaily_Cash_Position` ($1,563,685.75 across 9 rows, average $173,742.86) must equal total `tabBank_Transaction_reporting_replica` volume ($1,563,685.75).
- **Unapplied Wire Pool (`2026-08-01`)** = 35 rows in `view_candidate_wires_for_cash_app_2026_08_01` totaling $445,198.91 (average $12,719.97, operational date `2026-07-31`).
- **Payment Allocation Gap** = `tabPayment_Entry` gross amount ($1,303,111.57 across 88 rows, average $14,808.09) minus `tabPayment_Entry_Reference` allocated amount ($677,495.76 across 88 rows, average $7,698.82).

## 3. Object & Job Encodings

| Stored Object / Identifier | Meaning | Counts toward BI Treasury Totals |
| --- | --- | --- |
| `tabBank_Transaction_reporting_replica` | Nightly BI reporting table (105 rows). | Yes |
| `tabBank_Transaction` | Operational source table (105 rows). | No (use replica for BI) |
| `bi_treasury_replica_sync` | ETL job identifier in `tabEtl_Job_Run` (3 runs logged). | N/A |
| `tabAR_Aging_Snapshot` | Unpopulated snapshot table (0 rows). | No |
| `tabUnallocated_Cash_Summary` | Unpopulated summary table (0 rows). | No |

## 4. Reporting Caveats

- **Statement Import Lag**: `tabBank_Statement_Import` (9 rows), `tabBank_Transaction`, and `tabBank_Transaction_reporting_replica` only contain records through `2026-08-02`, whereas `tabPayment_Entry` (88 rows), `tabCash_Application_Exception` (25 rows), and `tabDaily_Billing_Summary` (9 rows) include `2026-08-03` activity.
- **Empty Summary Tables**: `tabAR_Aging_Snapshot`, `tabCredit_Limit_Alert`, and `tabUnallocated_Cash_Summary` contain `0` rows; dashboards must compute unallocated cash and aging directly from `tabSales_Invoice` (570 rows, $5,732,685.40) and `tabPayment_Entry_Reference`.