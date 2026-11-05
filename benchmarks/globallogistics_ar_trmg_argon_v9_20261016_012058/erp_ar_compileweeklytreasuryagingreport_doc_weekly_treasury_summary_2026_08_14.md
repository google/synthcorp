# Weekly Treasury and Credit Pack Reference (`doc_erp_ar_weekly_treasury_summary_week0.md`)

As of `2026-08-14 20:00:00` (`as_of_date = '2026-08-14'`), across 1 company (`tabCompany`), 50 customers (`tabCustomer`), and 3 house bank accounts (`tabBank_Account`).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Aging Snapshot | Point-in-time AR balance per customer in `tabAR_Aging_Snapshot` (100 total rows across `2026-08-07` and `2026-08-14`; $10,447,124.38 cumulative gross). |
| Flagged Customer | Account in `tabCredit_Limit_Alert` (4 total rows across `2026-08-07` and `2026-08-14`, $775,290.74 gross) breaching the 85.0% credit utilization threshold. |
| Unallocated Cash | Unapplied and suspense cash in `tabUnallocated_Cash_Summary` (6 total rows across 3 house bank accounts and 2 weekly snapshots; $4,621,488.91 cumulative). |
| Cash App Exception | Unmatched remittance in `tabCash_Application_Exception` (131 rows from `2026-08-01` to `2026-08-14`). |

## 2. Metrics & Thresholds (`as_of_date = '2026-08-14'`)

- **Total AR Outstanding** = `total_bucket_0_30` + `total_bucket_31_60` + `total_bucket_61_90` + `total_bucket_90_plus` = **$5,124,284.58** from `tabAR_Aging_Snapshot` (50 rows for `2026-08-14`; prior week `2026-08-07` totaled $5,322,839.80).
- **Credit Utilization Alert Threshold** = **85.0%**; `flagged_customer_count` = **1** active flagged customer account on `2026-08-14` in `tabCredit_Limit_Alert`.
- **Total Unallocated Cash** = **$2,903,117.03** (`total_unallocated_cash`) summed across the 3 house bank accounts in `tabUnallocated_Cash_Summary` for `2026-08-14` (prior week `2026-08-07` totaled $1,718,371.88 across 3 rows).
- **Net Applied Payments** = $3,304,422.58 across 442 rows in `tabPayment_Entry_Reference` out of $5,610,387.16 across 442 rows in `tabPayment_Entry`.

## 3. Aging Bucket & Snapshot Encodings

| Stored Bucket / View | Meaning | `2026-08-14` Balance | Counts in `total_ar_outstanding` |
| --- | --- | --- | --- |
| `total_bucket_0_30` | 0–30 days past due (`tabAR_Aging_Snapshot`) | $3,240,311.52 | Yes |
| `total_bucket_31_60` | 31–60 days past due (`tabAR_Aging_Snapshot`) | $905,080.99 | Yes |
| `total_bucket_61_90` | 61–90 days past due (`tabAR_Aging_Snapshot`) | $737,808.89 | Yes |
| `total_bucket_90_plus` | 90+ days past due (`tabAR_Aging_Snapshot`) | $241,083.18 | Yes |
| `view_weekly_treasury_aging_pack_2026_08_14` | Pre-aggregated weekly pack view (1 row) | N/A | Rollup view |

## 4. Reporting Caveats

- **Two-week snapshot tables**: `tabAR_Aging_Snapshot` (100 rows), `tabCredit_Limit_Alert` (4 rows), and `tabUnallocated_Cash_Summary` (6 rows) retain both `2026-08-07` and `2026-08-14` snapshots; always filter by `as_of_date = '2026-08-14'`.
- **Bank feed & ETL lag**: `tabBank_Statement_Import` (42 rows), `tabBank_Transaction` (490 rows, $6,207,539.61), `tabDaily_Cash_Position` (42 rows), and `tabEtl_Job_Run` (13 rows) terminate on `2026-08-13`.
- **Replica and audit cutoff**: `tabBank_Transaction_reporting_replica` (455 rows, $5,859,677.31) and `tabSales_Invoice_audit_snapshot` (930 rows, $7,123,400.10 vs 1,010 rows, $7,406,038.00 in `tabSales_Invoice`) cut off at `2026-08-12`.