# BI Data Catalog and Treasury Dashboard Specification

Simulation state as of `2026-08-10 23:00:00`: 350 bank transactions ($4,947,732.13 across 3 bank accounts) from `2026-07-31` to `2026-08-09`, replicated across 10 nightly ETL runs (`2026-08-01` to `2026-08-10`).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Reporting copy of bank transactions | `tabBank_Transaction_reporting_replica` (350 rows); full mirror of `tabBank_Transaction` used by BI dashboards to isolate production tables from analytical queries. |
| `bi_treasury_replica_sync` | Nightly ETL job executing at 23:00 that refreshes `tabBank_Transaction_reporting_replica` from `tabBank_Transaction`. |
| ETL execution log | `tabEtl_Job_Run` (10 rows, `2026-08-01` to `2026-08-10`), recording one row per nightly execution of `bi_treasury_replica_sync`. |
| Candidate wires view | Daily operational views `view_candidate_wires_for_cash_app_2026_08_01` through `view_candidate_wires_for_cash_app_2026_08_10` (35 rows each), isolating prior-day bank transactions for cash application. |
| Daily cash position | `tabDaily_Cash_Position` (30 rows, `2026-07-31` to `2026-08-09`), aggregating daily activity per `tabBank_Account` (3 rows). |

## 2. Metrics & Reconciliation Formulas

- **Replica parity check** = `COUNT(*)` and `SUM` of gross amount in `tabBank_Transaction_reporting_replica` must equal `tabBank_Transaction`: 350 rows, $4,947,732.13 total ($14,136.38 average ticket).
- **Daily account cash position** = $4,947,732.13 across 30 rows in `tabDaily_Cash_Position` (3 rows in `tabBank_Account` × 10 statement days, $164,924.40 average per account-day), reconciling to `tabBank_Statement_Import` (30 rows).
- **Unapplied bank cash gap** = `tabBank_Transaction_reporting_replica` gross ($4,947,732.13) minus `tabPayment_Entry` gross ($4,298,223.09 across 306 rows; $14,046.48 average) = $649,509.04 pending entry.
- **Invoice allocation gap** = `tabPayment_Entry` gross ($4,298,223.09) minus `tabPayment_Entry_Reference` allocated amount ($2,717,209.03 across 306 rows; $8,879.77 average) = $1,581,014.06 unallocated to `tabSales_Invoice` (850 rows, $6,800,565.90).

## 3. Treasury Object Encodings

| Stored Object / Identifier | Meaning | Counts toward BI Treasury Cash |
| --- | --- | --- |
| `tabBank_Transaction_reporting_replica` | BI reporting source (350 rows, $4,947,732.13). | Yes |
| `tabBank_Transaction` | Operational source (350 rows, $4,947,732.13). | No (OLTP only; excluded from BI queries) |
| `bi_treasury_replica_sync` | ETL job identifier logged in `tabEtl_Job_Run` (10 runs). | N/A (Metadata) |
| `view_weekly_treasury_aging_pack_2026_08_07` | Point-in-time Friday summary view (1 row). | No (Point-in-time snapshot) |

## 4. Reporting Caveats

- **T-1 statement lag**: At `2026-08-10 23:00:00`, `tabEtl_Job_Run`, `tabPayment_Entry` (306 rows), `tabCash_Application_Exception` (93 rows), and `tabDaily_Billing_Summary` (30 rows) reach `2026-08-10`, whereas `tabBank_Transaction_reporting_replica` and `tabBank_Statement_Import` contain data only through `2026-08-09` (`2026-07-31` to `2026-08-09`).
- **Candidate wire view date offset**: Views are named by cash-application work date, one day after the bank transaction date (e.g., `view_candidate_wires_for_cash_app_2026_08_01` has 35 rows totaling $445,198.91, average $12,719.97, with operational window `2026-07-31` to `2026-07-31`).
- **Friday-only snapshots**: `tabAR_Aging_Snapshot` (50 rows, $5,322,839.80), `tabUnallocated_Cash_Summary` (3 rows, $1,718,371.88), and `tabCredit_Limit_Alert` (3 rows, $564,121.10) are frozen at `2026-08-07` and are not updated by `bi_treasury_replica_sync`.