# BI Data Catalog and Treasury Dashboard Specification

Simulation state as of `2026-08-08 23:00:00`: 1 company (`tabCompany`), 3 bank accounts (`tabBank_Account`), 280 bank transactions (`2026-07-31` to `2026-08-07`), and 8 ETL job runs (`2026-08-01` to `2026-08-08`).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Reporting copy of bank transactions | `tabBank_Transaction_reporting_replica`, the BI target table mirroring `tabBank_Transaction` (280 rows). |
| `bi_treasury_replica_sync` | Nightly ETL job refreshing `tabBank_Transaction_reporting_replica` at 23:00; execution logs are stored in `tabEtl_Job_Run`. |
| Candidate wires view | Daily views `view_candidate_wires_for_cash_app_2026_08_01` through `2026_08_08` (35 rows each) staging wires for cash application. |
| Daily cash position | `tabDaily_Cash_Position` (24 rows across 3 bank accounts, `2026-07-31` to `2026-08-07`). |

## 2. Metrics & Parity Formulas

- **Replica Gross Amount** = $3,938,722.07 across 280 rows in `tabBank_Transaction_reporting_replica` (average $14,066.86), required to match `tabBank_Transaction` ($3,938,722.07 across 280 rows) after the 23:00 sync.
- **Daily Cash Position Total** = $3,938,722.07 across 24 rows in `tabDaily_Cash_Position` (average $164,113.42), reconciling exactly to `tabBank_Transaction_reporting_replica`.
- **Unallocated Cash Pool** = $1,718,371.88 across 3 rows in `tabUnallocated_Cash_Summary` (average $572,790.63) as of `2026-08-07`.
- **Payment Entry Conversion** = $3,457,357.69 across 246 rows in `tabPayment_Entry` (average $14,054.30), with $2,135,261.38 allocated across 246 rows in `tabPayment_Entry_Reference` (average $8,679.92).

## 3. ETL & Treasury Object Encodings

| Stored Object / Identifier | Meaning | Counts in BI Treasury Dashboards |
| --- | --- | --- |
| `bi_treasury_replica_sync` | Job identifier in `tabEtl_Job_Run` (8 total runs logged `2026-08-01` to `2026-08-08`). | Operational metadata only |
| `tabBank_Transaction_reporting_replica` | Reporting replica table (280 rows, `2026-07-31` to `2026-08-07`). | Yes (Primary BI source) |
| `tabBank_Transaction` | Production transactional table (280 rows, `2026-07-31` to `2026-08-07`). | No (Excluded from BI queries) |
| `view_weekly_treasury_aging_pack_2026_08_07` | Weekly aging summary view (1 row). | Yes |

## 4. Reporting Caveats

- Always query `tabBank_Transaction_reporting_replica` instead of `tabBank_Transaction` for BI dashboards to avoid locking production tables.
- `tabBank_Statement_Import` (24 rows), `tabBank_Transaction` (280 rows), and `tabBank_Transaction_reporting_replica` (280 rows) cover `2026-07-31` to `2026-08-07`; they lag one day behind `tabPayment_Entry` (246 rows) and `tabCash_Application_Exception` (73 rows), which run `2026-08-01` to `2026-08-08`.
- Verify that `tabEtl_Job_Run` shows a completed `bi_treasury_replica_sync` entry for the current date at `23:00:00` before trusting replica figures.
- Snapshot tables `tabAR_Aging_Snapshot` (50 rows, $5,322,839.80), `tabCredit_Limit_Alert` (3 rows, $564,121.10), and `tabUnallocated_Cash_Summary` (3 rows) hold point-in-time records for `2026-08-07` only.