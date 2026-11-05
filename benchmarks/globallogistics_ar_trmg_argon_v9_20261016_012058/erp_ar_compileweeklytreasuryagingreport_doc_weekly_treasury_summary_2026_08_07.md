# Weekly Treasury and Credit Pack Reference (`doc_erp_ar_weekly_treasury_summary_week0.md`)

Snapshot as of `2026-08-07 20:00:00` (`as_of_date = '2026-08-07'`). Covers 1 company (`tabCompany`), 50 customers (`tabCustomer`), and 3 house bank accounts (`tabBank_Account`).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Aging Snapshot | Point-in-time AR balance per customer in `tabAR_Aging_Snapshot` (50 rows on `2026-08-07`). |
| Credit Limit Alert | Customer row in `tabCredit_Limit_Alert` exceeding the 85.0% credit utilization threshold (3 rows on `2026-08-07`). |
| Unallocated Cash | Unapplied and suspense cash aggregated by house bank account in `tabUnallocated_Cash_Summary` (3 rows on `2026-08-07`). |
| Reporting Replica | `tabBank_Transaction_reporting_replica` (210 rows), lagging the primary `tabBank_Transaction` table (245 rows). |

## 2. Metrics & Thresholds

- **Total AR Outstanding** = `total_bucket_0_30` ($2,967,744.51) + `total_bucket_31_60` ($1,195,347.41) + `total_bucket_61_90` ($1,103,996.38) + `total_bucket_90_plus` ($55,751.50) = `$5,322,839.80` across 50 records in `tabAR_Aging_Snapshot` (average $106,456.80).
- **Credit Utilization Threshold** = `85.0%`. Flagged accounts (`flagged_customer_count = 3`) in `tabCredit_Limit_Alert` total `$564,121.10` in exposure (average $188,040.37).
- **Total Unallocated Cash** = `$1,718,371.88` (`total_unallocated_cash`) across 3 house bank accounts in `tabUnallocated_Cash_Summary` (average $572,790.63 per bank account).
- **Unapplied Payment Spread** = `tabPayment_Entry` gross amount ($3,021,324.70 across 212 rows) minus `tabPayment_Entry_Reference` allocated amount ($1,848,368.61 across 212 rows), plus unposted bank credits.

## 3. AR Aging & Treasury Summary (`2026-08-07`)

| Metric / Bucket | Source Table | Stored Rollup Key | Row Count | Amount ($) | Counts in Total AR |
| --- | --- | --- | --- | --- | --- |
| 0–30 Days Past Due | `tabAR_Aging_Snapshot` | `total_bucket_0_30` | 50 | $2,967,744.51 | Yes |
| 31–60 Days Past Due | `tabAR_Aging_Snapshot` | `total_bucket_31_60` | 50 | $1,195,347.41 | Yes |
| 61–90 Days Past Due | `tabAR_Aging_Snapshot` | `total_bucket_61_90` | 50 | $1,103,996.38 | Yes |
| 90+ Days Past Due | `tabAR_Aging_Snapshot` | `total_bucket_90_plus` | 50 | $55,751.50 | Yes |
| Flagged Credit Accounts | `tabCredit_Limit_Alert` | `flagged_customer_count` | 3 | $564,121.10 | Subset of AR |
| Unallocated / Suspense Cash | `tabUnallocated_Cash_Summary` | `total_unallocated_cash` | 3 | $1,718,371.88 | No (Liability/Unapplied) |

## 4. Reporting Caveats

- `tabBank_Transaction` and `tabBank_Statement_Import` only cover `2026-07-31` to `2026-08-06` (245 rows, $3,566,740.49), whereas `tabPayment_Entry` and `tabSales_Invoice` (730 rows, $6,367,294.30) run through `2026-08-07`.
- `tabBank_Transaction_reporting_replica` stops at `2026-08-05` (210 rows, $3,112,078.66) matching the last `tabEtl_Job_Run` window (`2026-08-01` to `2026-08-06`, 6 rows); never use the replica for `2026-08-07` cash positions.
- `tabCash_Application_Exception` holds 65 unresolved rows (`2026-08-01` to `2026-08-07`), and daily `view_candidate_wires_for_cash_app_2026_08_01` through `_07` each hold 35 rows ($445,198.91 from `2026-07-31`).
- Single-row rollup view `view_weekly_treasury_aging_pack_2026_08_07` (1 row) pre-aggregates the `2026-08-07` aging figures above.