# Store s08 Daily Sales Flash Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Net register sales from completed ticket items minus discounts, excluding tax and voided lines. |
| Daily Sales Flash | Intraday operational revenue snapshot captured in `view_daily_sales_flash_summary_2026_08_23`. |
| Void Count | Sum of cancelled transactions or item reversals recorded in `pos_voids_raw` or `receipt_voids`. |
| Z-Report | Final register reconciliation record stored in `pos_s08_z_reports` (44 rows, 2026-08-01 to 2026-08-22). |

## 2. Bespoke Metrics and Formulas

- **Store s08 ZREL Net Sales** = SUM(`pos_s08_ticket_items.item_price`) less discounts; flash reported amount is $997.65.
- **Store s08 Cumulative Ticket Gross** = SUM(`pos_s08_tickets.total_amount`); exactly $21,931.04 across 1,988 tickets (average ticket $11.03).
- **Store s08 Tender Settlements** = SUM(`pos_s08_tenders.tender_amount`); reconciles to $23,358.28 across 1,921 tenders.
- **Flash Void Rate** = `void_count` ÷ ticket volume; flash reflects 0 voids against current active dayparts.

## 3. Flash Summary by Store

| Store ID | Code | ZREL Net Sales | Void Count | Counts in Flash Total |
| --- | --- | --- | --- | --- |
| 1 | s01 | $1,728.65 | 0 | Yes |
| 2 | s02 | $1,815.30 | 0 | Yes |
| 3 | s03 | $1,389.01 | 0 | Yes |
| 4 | s04 | $1,113.60 | 0 | Yes |
| 5 | s05 | $1,379.38 | 0 | Yes |
| 6 | s06 | $1,174.12 | 0 | Yes |
| 7 | s07 | $1,111.72 | 0 | Yes |
| 8 | s08 | $997.65 | 0 | Yes |

## 4. Reporting Caveats

- `view_daily_sales_flash_summary_2026_08_23` covers the 8 corporate stores; franchise network revenue reports separately in `franchise_daily_sales_reports` (264 rows, $15,376.00).
- Flash tables record 0 voids for store 8, though overall historical operations include 306 raw POS voids (`pos_voids_raw`) and 345 receipt voids (`receipt_voids`).
- Store s08 ticket line volume in `pos_s08_ticket_items` is 5,003 rows ($22,590.40 gross amount, $4.52 average item amount) across 1,988 tickets.
- Register closure records in `pos_s08_z_reports` cover through 2026-08-22; simulation timestamp 2026-08-23 15:30:00 flash figures represent unclosed session data.