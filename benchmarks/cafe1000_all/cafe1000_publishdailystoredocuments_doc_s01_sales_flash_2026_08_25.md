# Store s01 Daily Sales Flash Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Released net sales amount post-reconciliation, excluding tax and voided transactions. |
| Daily Sales Flash | Daily automated snapshot of store-level performance stored in `view_daily_sales_flash_summary_YYYY_MM_DD`. |
| Void Count | Sum of invalidated transactions within the reporting window, logged via `receipt_voids` and `pos_voids_raw`. |
| Z-Report | End-of-day register closure report from `pos_s01_z_reports` used for daily sales balancing. |

## 2. Metric Formulas and Thresholds

- **Flash Net Sales** = SUM(`zrel_net_sales`) grouped by `store_id`; Store 1 evaluates to $1,617.31 (network stores 1–8 sum to $10,080.60).
- **Daily Void Total** = SUM(`void_count`) from POS daily summaries; benchmark evaluates to 0 voids across stores 1 through 8.
- **Store s01 Average Ticket** = SUM(`gross_amount`) ÷ COUNT(`pos_s01_tickets`) = $35,494.90 ÷ 3,101 = $11.45.
- **Register Tender Discrepancy** = SUM(`pos_s01_tenders.amount`) ($37,822.15 across 3,010 records) − SUM(`pos_s01_tickets.amount`) ($35,494.90) = $2,327.25.

## 3. Status Encodings

| Stored value | Meaning | Counts toward net sales |
| --- | --- | --- |
| `ZREL` | Released and finalized sales transaction | Yes |
| `VOID` | Cancelled pre-tender or voided post-ring transaction | No |
| `REFUND` | Settled return transaction (`refunds`, 48 records, $352.00) | No |

## 4. Reporting Caveats

- `view_daily_sales_flash_summary_YYYY_MM_DD` views strictly contain 8 rows each, covering corporate store IDs 1 through 8.
- Store s01 metrics span 72 Z-reports (`pos_s01_z_reports`) and 3,101 tickets between 2026-08-01 and 2026-08-24.
- Total POS void inventory comprises 334 rows in `pos_voids_raw` and 372 rows in `receipt_voids`, but daily flash snapshots isolate same-day voids (0 for current reporting cut).
- POS export reconciliation relies on 408 system-wide Z-reports across 24 terminal configurations in `registers`.