# Store s02 Daily Sales Flash Reference

Operational revenue flash reference for store s02 and network daily sales reconciliations as of 2026-08-12 15:30:00.

## Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Net revenue recognized from register close reports (`pos_z_reports` / Z-reports) excluding tax and refunds. |
| Total Void Count | Number of line or ticket voids cancelled prior to tender completion (`pos_voids_raw` / `receipt_voids`). |
| Z-Report | Final end-of-day register balancing record stored in `pos_z_reports` (187 network rows across 18 registers). |
| Cash Variance | Difference between counted drawer cash and expected tender total recorded in `register_reconciliations`. |

## Metrics & Bespoke Formulas

- **Flash ZREL Net Sales**: Stored metric per store day. For store 2 (s02), benchmark is $1,381.66 across 1,384 tickets (`pos_s02_tickets`).
- **Network Flash Total**: Sum of `zrel_net_sales` across stores 1–8 equals $8,713.59 ($1,319.08 + $1,381.66 + $906.06 + $1,142.70 + $868.04 + $1,021.79 + $861.23 + $1,073.03).
- **Void Count Threshold**: Flash void count reads 0 across all 8 reporting stores; any day with `void_count > 0` requires audit against `receipt_voids` (181 rows network-wide).
- **Drawer Variance Formula**: `counted_amount` − `expected_amount` from `cash_drawer_counts` (216 rows). 72 variance events recorded in `int_cash_variances` totaling -$19.00.

## Flash Sales Summary (Stores 1–8)

| Store ID | Store Tag | ZREL Net Sales | Void Count | Verified Status |
| --- | --- | --- | --- | --- |
| 1 | s01 | $1,319.08 | 0 | Reconciled |
| 2 | s02 | $1,381.66 | 0 | Reconciled |
| 3 | s03 | $906.06 | 0 | Reconciled |
| 4 | s04 | $1,142.70 | 0 | Reconciled |
| 5 | s05 | $868.04 | 0 | Reconciled |
| 6 | s06 | $1,021.79 | 0 | Reconciled |
| 7 | s07 | $861.23 | 0 | Reconciled |
| 8 | s08 | $1,073.03 | 0 | Reconciled |

## Reporting Caveats

- Store s02 has 33 Z-reports (`pos_s02_z_reports`) spanning 2026-08-01 through 2026-08-11; do not join post-close transactions dated 2026-08-12 into completed flash aggregates.
- Total tender volume for s02 is $14,464.87 across 1,326 tenders (`pos_s02_tenders`), while ticket totals reflect $13,706.78 across 1,384 tickets; variance stems from unfinalized or multi-tender splits.
- Flash summaries omit franchise units (franchisees f01–f12 have separate reporting in `franchise_daily_sales_reports` totaling 132 rows and $7,656.00).