# Weekly Treasury and Credit Pack Reference (`doc_erp_ar_weekly_treasury_summary_week0.md`)

Snapshot as of `2026-08-21 20:00:00` (`as_of_date = '2026-08-21'`) across 1 company (`tabCompany`), 50 customers (`tabCustomer`), and 3 house bank accounts (`tabBank_Account`).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Aging Snapshot | Point-in-time AR balance per customer in `tabAR_Aging_Snapshot` (150 rows across 3 weekly runs: `2026-08-07`, `2026-08-14`, `2026-08-21`). |
| Flagged Customer | Account in `tabCredit_Limit_Alert` exceeding the 85.0% credit utilization threshold on a given `as_of_date`. |
| Unallocated Cash | Unapplied and suspense cash receipts by house bank account in `tabUnallocated_Cash_Summary` (9 rows total; 3 rows per `as_of_date`). |
| Weekly Aging Pack View | Single-row summary view (`view_weekly_treasury_aging_pack_2026_08_21`, 1 row) aggregating the weekly snapshot. |

## 2. Metrics & Thresholds (as of 2026-08-21)

- **Total AR Outstanding** = `total_bucket_0_30` + `total_bucket_31_60` + `total_bucket_61_90` + `total_bucket_90_plus` from `tabAR_Aging_Snapshot` WHERE `as_of_date = '2026-08-21'` = **$5,607,193.81** (50 customer rows; cumulative 3-week table gross across 150 rows is $16,054,318.19).
- **Credit Utilization Alert Threshold** = 85.0% utilization in `tabCredit_Limit_Alert`. For `as_of_date = '2026-08-21'`, `flagged_customer_count` = **1** account (out of 5 cumulative alert rows totaling $996,168.91 from `2026-08-07` to `2026-08-21`).
- **Total Unallocated Cash** = SUM of unapplied and suspense cash balances in `tabUnallocated_Cash_Summary` across all 3 `tabBank_Account` records WHERE `as_of_date = '2026-08-21'` = **$3,605,427.59** (out of $8,226,916.50 cumulative across 9 rows).

## 3. Aging Bucket Encodings (`as_of_date = '2026-08-21'`)

| Stored Bucket / Metric Key | Meaning | 2026-08-21 Balance | Counts toward `total_ar_outstanding` |
| --- | --- | --- | --- |
| `total_bucket_0_30` | 0–30 days past due (`tabAR_Aging_Snapshot`) | $3,790,051.42 | Yes |
| `total_bucket_31_60` | 31–60 days past due (`tabAR_Aging_Snapshot`) | $594,902.89 | Yes |
| `total_bucket_61_90` | 61–90 days past due (`tabAR_Aging_Snapshot`) | $881,197.06 | Yes |
| `total_bucket_90_plus` | 90+ days past due (`tabAR_Aging_Snapshot`) | $341,042.44 | Yes |
| `total_unallocated_cash` | Unapplied/suspense cash (`tabUnallocated_Cash_Summary`) | $3,605,427.59 | No (reported separately by house bank) |

## 4. Reporting Caveats

- **Multi-week snapshot tables**: `tabAR_Aging_Snapshot` (150 rows), `tabCredit_Limit_Alert` (5 rows), and `tabUnallocated_Cash_Summary` (9 rows) retain historical snapshots from `2026-08-07` to `2026-08-21`. Queries must filter by `as_of_date = '2026-08-21'`.
- **Bank feed cutoff**: `tabBank_Statement_Import` (63 rows) and `tabBank_Transaction` (735 rows, $7,748,824.63) end on `2026-08-20`, whereas `tabPayment_Entry` (658 rows, $6,976,720.76) and `tabSales_Invoice` (1,290 rows, $8,511,247.00) include postings through `2026-08-21`.
- **Stale reporting replica**: `tabBank_Transaction_reporting_replica` (595 rows, $6,883,817.43) lags behind production with latest records at `2026-08-16` (`tabEtl_Job_Run` latest run `2026-08-18`); never use it for the `2026-08-21` pack.