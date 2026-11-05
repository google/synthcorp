# Store s08 Daily Sales Flash Reference

## Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Net sales recognized from POS register sessions excluding voids and item discounts. |
| Daily Sales Flash | Daily preliminary revenue summary across operating stores (`view_daily_sales_flash_summary_*`). |
| Void Count | Total cancelled line items or tickets recorded prior to tender completion. |

## Bespoke Metric Formulas

- **Store Flash Net Sales** = SUM(`zrel_net_sales`) aggregated from `view_daily_sales_flash_summary_2026_08_27`; Store 8 reports $1,077.03.
- **Void Incident Count** = COUNT(`void_id`) from `receipt_voids` (400 rows total) and `pos_voids_raw` (362 rows total); flash evaluates to 0 for Store 8.
- **Average Ticket Value** = SUM(`gross_amount`) ÷ COUNT(`ticket_id`) from `pos_s08_tickets` ($25,821.12 ÷ 2,273 records = $11.36).

## Status Encodings

| Stored value | Meaning | Counts toward net revenue |
| --- | --- | --- |
| `ZREL` | Net revenue recognized for daily flash reporting | Yes |
| `COMPLETED` | Fully tendered ticket in register session | Yes |
| `VOID` | Cancelled line or aborted ticket before tender | No |
| `REFUND` | Post-tender reversal (48 system records, $352.00) | No |

## Flash Summary Baseline

| Store ID | ZREL Net Sales ($) | Void Count |
| --- | --- | --- |
| 1 | 1501.42 | 0 |
| 2 | 1950.34 | 0 |
| 3 | 1272.29 | 0 |
| 4 | 1083.50 | 0 |
| 5 | 1071.85 | 0 |
| 6 | 1037.41 | 0 |
| 7 | 1282.91 | 0 |
| 8 | 1077.03 | 0 |

## Reporting Caveats

- Store s08 reflects $1,077.03 ZREL net sales and 0 voids in the daily flash against 2,273 cumulative POS tickets totaling $25,821.12.
- POS Z-reports for store s08 (`pos_s08_z_reports`) capture 52 closed register sessions between 2026-08-01 and 2026-08-26.
- Total tender volume for store s08 (`pos_s08_tenders`) is $27,526.70 across 2,197 records; delta to ticket items ($26,583.10 across 5,872 items) reflects tips and tax adjustments.
- System-wide refunds total 48 records ($352.00); flash tables reflect pre-refund operational totals.