# Store s01 Daily Sales Flash Reference

## Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Register-released net sales after line deductions in daily flash summaries. |
| Daily Sales Flash | Operational 8-store summary view (`view_daily_sales_flash_summary_*`) tracking stores 1 through 8. |
| Void Count | Tally of invalidated transactions recorded in `receipt_voids` and `pos_voids_raw`. |
| Z-Report | POS end-of-day register settlement record (`pos_s01_z_reports`). |

## Metric Formulas and Thresholds

- **ZREL Net Sales** = SUM(`zrel_net_sales`) from flash summaries; Store 1 records 1728.79, and the 8-store total is 10223.58.
- **Total Void Count** = COUNT(`receipt_voids.void_id`); yields 0 across all 8 stores in the daily flash payload.
- **POS s01 Ticket Gross** = SUM(`pos_s01_tickets.gross_amount`); totals $28,674.15 across 2,605 tickets (average $11.01).
- **POS s01 Tender Volume** = SUM(`pos_s01_tenders.amount`); totals $30,554.56 across 2,526 records (average $12.10).

## Status Code Encodings

| Stored value | Meaning | Counts toward net sales |
| --- | --- | --- |
| `ZREL` | Released register net transaction. | Yes |
| `VOID` | Cancelled ticket line (`pos_voids_raw`: 283 rows; `receipt_voids`: 316 rows). | No |
| `REFUND` | Settled return transaction (`refunds`: 40 rows, $264.00 total). | No |

## Reporting Caveats

- Daily flash records show `void_count = 0` across stores 1 to 8, whereas global transactional tables hold 316 `receipt_voids`.
- Store 1 POS history (`pos_s01_tickets`, `pos_s01_z_reports`) covers 2026-08-01 to 2026-08-20, preceding the 2026-08-21 15:30:00 simulation timestamp.
- Store 1 contributes $1,728.79 (16.91%) of the $10,223.58 combined net sales across all 8 reporting stores.
- Register reconciliation tables contain 378 records; daily sales flash figures generate prior to final cash drawer closure.