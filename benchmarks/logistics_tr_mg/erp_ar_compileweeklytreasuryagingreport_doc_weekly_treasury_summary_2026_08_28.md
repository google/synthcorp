# Weekly Treasury and Credit Pack Reference (`doc_erp_ar_weekly_treasury_summary_week0.md`)

Snapshot as of `2026-08-28 20:00:00` (`as_of_date = '2026-08-28'`). Covers 50 customers in `tabCustomer`, 3 house bank accounts in `tabBank_Account`, and 1,570 invoices in `tabSales_Invoice` ($9,579,744.90 gross across `2026-04-03` to `2026-08-28`).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Aging Snapshot | Weekly point-in-time AR balance per customer in `tabAR_Aging_Snapshot` (200 rows across 4 weekly runs: `2026-08-07` to `2026-08-28`). |
| Credit Limit Alert | Row in `tabCredit_Limit_Alert` (6 total rows across `2026-08-07` to `2026-08-28`, totaling $1,229,902.52) triggered when customer utilization exceeds 85.0%. |
| Unallocated Cash | Unapplied and suspense cash balances per house bank account in `tabUnallocated_Cash_Summary` (12 rows across 4 weekly runs, totaling $12,486,826.05). |
| Cash Application Exception | Unmatched remittance in `tabCash_Application_Exception` (279 rows from `2026-08-01` to `2026-08-28`). |

## 2. Metrics & Thresholds (As of 2026-08-28)

- **Total AR Outstanding** = `total_bucket_0_30` + `total_bucket_31_60` + `total_bucket_61_90` + `total_bucket_90_plus` from `tabAR_Aging_Snapshot` WHERE `as_of_date = '2026-08-28'`, equaling **$5,929,708.62** (50 customer rows; `view_weekly_treasury_aging_pack_2026_08_28`).
- **Credit Utilization Threshold** = 85.0% of credit limit; `tabCredit_Limit_Alert` records **1** `flagged_customer_count` for `as_of_date = '2026-08-28'`.
- **Total Unallocated Cash** = SUM of unapplied and suspense cash in `tabUnallocated_Cash_Summary` WHERE `as_of_date = '2026-08-28'` across the 3 `tabBank_Account` records, equaling **$4,259,909.55**.
- **Net Cash Applied Ratio** = `tabPayment_Entry_Reference` ($5,101,886.71 across 890 rows) ÷ `tabPayment_Entry` ($8,574,670.50 across 890 rows).

## 3. Aging Bucket Encodings (`2026-08-28` Run)

| Stored bucket | Meaning | 2026-08-28 Balance | Counts toward Total AR |
| --- | --- | --- | --- |
| `total_bucket_0_30` | 0–30 days past due | $4,161,771.05 | Yes |
| `total_bucket_31_60` | 31–60 days past due | $507,215.29 | Yes |
| `total_bucket_61_90` | 61–90 days past due | $850,712.51 | Yes |
| `total_bucket_90_plus` | 90+ days past due | $410,009.77 | Yes |

## 4. Reporting Caveats

- `tabAR_Aging_Snapshot` ($21,984,026.81 total) and `tabUnallocated_Cash_Summary` ($12,486,826.05 total) store 4 weekly snapshots (`2026-08-07`, `2026-08-14`, `2026-08-21`, `2026-08-28`); always filter by `as_of_date = '2026-08-28'`.
- `tabBank_Transaction` (980 rows, $9,361,796.26) and `tabDaily_Cash_Position` (84 rows) end at `2026-08-27`, lagging `tabPayment_Entry` (`2026-08-28`) by one day.
- `tabBank_Transaction_reporting_replica` is stale (595 rows, $6,883,817.43, latest record `2026-08-16` after `tabEtl_Job_Run` stopped on `2026-08-18`); never use it for week 0 treasury reporting.
- `tabSales_Invoice_audit_snapshot` (930 rows, $7,123,400.10) is frozen at `2026-08-12`.