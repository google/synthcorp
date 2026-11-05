# Store s08 Operations Review - Week Ending 2026-08-14 18:00:00

## Terminology

| Term | Definition |
| --- | --- |
| Throughput | Count of fulfilled transactions logged in `receipts` and `pos_s08_tickets`. |
| Net Sales | Revenue from line item totals less discounts in `daily_sales_summary.net_sales`. |
| Labor Hours | Clocked shift duration logged in `time_punches` (`regular_hours` + `overtime_hours`). |
| Guest CSAT | Customer feedback recorded in `zd_satisfaction_ratings` and `customer_surveys`. |

## Metrics and Thresholds

- **Sales Variance**: `(SUM(net_sales) - LAG(SUM(net_sales))) / LAG(SUM(net_sales))` reading `weekly_store_sales_summary.net_sales`. Week ending 2026-08-14 ($60,665.80) grew +27.22% over week ending 2026-08-07 ($47,685.81).
- **Daily Throughput**: `receipt_count / 7` from `weekly_store_sales_summary.receipt_count`. Week ending 2026-08-14 averaged 732.0 receipts/day (5,124 total) versus 733.9 receipts/day (5,137 total) prior week.
- **Tax Collection Ratio**: `SUM(tax_collected) / SUM(net_sales)`. Recorded at 8.50% ($5,157.82 tax / $60,665.80 sales) for week ending 2026-08-14 versus 8.51% ($4,056.15 tax / $47,685.81 sales) prior week.
- **Labor Productivity**: `SUM(net_sales) / SUM(hours_worked)` reading `int_daily_store_sales` and `int_labor_hours` (gross 2,481.50 hours across 40 rows).

## Status Encodings

| Stored Value | Meaning | Counts Toward Volume |
| --- | --- | --- |
| `completed` | Fulfilled order with valid tender in `fct_receipts` | Yes |
| `voided` | Cancelled order before handover in `receipt_voids` (210 system rows) | No |
| `refunded` | Post-tender reversal in `refunds` (24 system rows, $104.00 total) | No |

## Reporting Caveats

- Simulation timestamp is 2026-08-14 17:00:00; data through the review window ending 18:00:00 excludes unfinalized current-hour sales.
- Register closure table `pos_s08_z_reports` covers 26 records from 2026-08-01 through 2026-08-13; 2026-08-14 closes after operating hours.
- Table `view_survey_recipients_and_rate_2026_08_14` has 0 rows; guest satisfaction metrics must read `zd_satisfaction_ratings` (257 rows) or `customer_surveys` (16 rows).
- Delivery partner sales (`dd_orders`: 790 rows, `ue_orders`: 728 rows) reconcile through payout files (`dd_payouts`, `ue_settlements`) rather than register cash drawers.