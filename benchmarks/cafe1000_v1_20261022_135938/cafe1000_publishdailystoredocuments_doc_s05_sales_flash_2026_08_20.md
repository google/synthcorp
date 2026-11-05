# Store s05 Daily Sales Flash Reference

## Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Recognized sales revenue derived from completed POS ticket lines net of taxes and discounts. |
| Void Count | Total cancelled transactions or line removals logged in `receipt_voids` and `pos_voids_raw`. |
| Daily Sales Flash | Daily summary metric aggregated across stores in `view_daily_sales_flash_summary_*`. |
| Z-Report | End-of-day register closure report logged in `pos_s05_z_reports` and `pos_z_reports`. |

## Metric Formulas and Thresholds

- **ZREL Net Sales** = SUM(`pos_s05_tickets.total_amount`) filtered by non-void completed status; evaluates to $1,299.07 for Store 5 in the daily flash.
- **Void Count** = COUNT(`receipt_voids.void_id`) or COUNT(`pos_voids_raw.void_id`) per store day; evaluates to 0 voids for Store 5 flash reporting.
- **Average Ticket Value** = SUM(`pos_s05_tickets.gross_amount`) ÷ COUNT(`ticket_id`); cumulative benchmark is $10.74 ($17,334.90 across 1,614 tickets).
- **Tender Variance** = SUM(`pos_s05_tenders.amount`) − SUM(`pos_s05_tickets.total_amount`); cumulative tenders run at $18,376.17 across 1,561 records.

## Status Encodings

| Stored Value | Meaning | Counts Toward Revenue |
| --- | --- | --- |
| `ZREL` | Recognized revenue sales line item in flash reporting | Yes |
| `VOID` | Cancelled ticket line item in `pos_voids_raw` (268 rows) or `receipt_voids` (302 rows) | No |
| `REFUND` | Settled return recorded in `refunds` (40 rows, $264.00 total) | No |

## Reporting Caveats

- Store 5 daily flash records $1,299.07 in `zrel_net_sales` with 0 voids, ranking fourth highest among the 8 reporting stores.
- The 8 flash stores report zero voids across all sites: Store 1 ($2,150.81), Store 2 ($1,897.86), Store 8 ($1,316.82), Store 5 ($1,299.07), Store 4 ($1,182.83), Store 7 ($1,175.75), Store 3 ($1,160.67), and Store 6 ($929.11).
- Cumulative Store 5 operational tables contain 1,614 tickets ($17,334.90), 3,941 ticket items ($17,804.75), and 38 Z-reports covering 2026-08-01 to 2026-08-19.
- System-wide daily shift balancing tracks exactly 360 `register_reconciliations` rows and 360 `cash_drawer_counts` rows.