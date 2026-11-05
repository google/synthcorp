# Store s05 Daily Sales Flash Reference

## Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Net POS sales derived from completed, revenue-recognized register receipts. |
| Daily Sales Flash | Daily preliminary revenue summary aggregated across stores 1 through 8 prior to final reconciliation. |
| Void Count | Sum of aborted line items or cancelled orders logged in `receipt_voids` or `pos_voids_raw`. |
| Z-Report | Final end-of-day POS register settlement snapshot stored in `pos_s05_z_reports`. |

## Bespoke Metric Formulas

- **Flash Net Sales** = SUM(`zrel_net_sales`) from `view_daily_sales_flash_summary_*` filtered by `store_id = 5`; evaluates to $868.04 across the snapshot.
- **Store Flash Void Count** = SUM(`void_count`) from daily flash summary tables; threshold is 0 for store 5 in the flash report.
- **Tender Variance** = SUM(`pos_s05_tenders.amount`) ($9,908.59, 887 rows) minus SUM(`pos_s05_tickets.total`) ($9,370.35, 918 rows).
- **Average Item Revenue** = SUM(`pos_s05_ticket_items.amount`) ($9,637.50) divided by COUNT(*) (2,176 rows), yielding $4.43 per item.

## Status Encodings

| Stored value | Meaning | Counts |
| --- | --- | --- |
| `ZREL` | Validated sales transaction cleared for revenue recognition. | Yes |
| `VOID` | Cancelled line or order pre-settlement; zeroed in flash sales. | No |

## Reporting Caveats

- Store 5 daily flash net sales of $868.04 reflects single-day flash extraction; cumulative table `pos_s05_tickets` covers 918 records totaling $9,370.35.
- All eight stores in the daily flash reported 0 voids, including store 1 ($1,319.08), store 2 ($1,381.66), store 3 ($906.06), store 4 ($1,142.70), store 6 ($1,021.79), store 7 ($861.23), and store 8 ($1,073.03).
- `pos_s05_z_reports` contains 22 historical records covering register session closings from 2026-08-01 through 2026-08-11.
- Flash tables `view_daily_sales_flash_summary_2026_08_01` through `view_daily_sales_flash_summary_2026_08_12` contain exactly 8 rows each, corresponding to store IDs 1 through 8.