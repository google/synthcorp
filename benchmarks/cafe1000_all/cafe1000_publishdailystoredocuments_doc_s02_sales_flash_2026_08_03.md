# Store s02 Daily Sales Flash Reference

Operational window: 2026-08-01 to 2026-08-03 15:30:00, timezone `America/Los_Angeles`.

## Terminology

| Term | Definition |
| --- | --- |
| Daily Sales Flash | Preliminary end-of-day register reporting capturing cleared sales and operational exceptions. |
| ZREL Net Sales | Net sales amount derived from POS terminal register closure Z-reports (`pos_z_reports`). |
| Void Count | Total count of voided receipts or line items posted prior to tender finalization. |

## Bespoke Metric Formulas & Thresholds

- **ZREL Net Sales** = SUM(`zrel_net_sales`) sourced from daily flash views (`view_daily_sales_flash_summary_2026_08_01` through `2026_08_03`); Store 2 registers 1061.89.
- **Store Flash Void Count** = SUM(`void_count`) from the daily flash summary; fixed at 0 across all 8 reporting stores.
- **Store 2 Ticket Average** = SUM(`pos_s02_tickets.amount`) ÷ COUNT(`ticket_id`); evaluates to $2,182.40 ÷ 255 = $8.56.
- **Tender Variance** = SUM(`pos_s02_tenders.amount`) − SUM(`pos_s02_tickets.amount`); evaluates to $2,337.67 (246 rows) − $2,182.40 (255 rows) = $155.27.

## Status Encodings & Store Flash Metrics

| Stored value | Meaning | Counts |
| --- | --- | --- |
| `store_id = 1` | Store s01: 1000.70 ZREL net sales, 0 voids | Yes |
| `store_id = 2` | Store s02: 1061.89 ZREL net sales, 0 voids | Yes |
| `store_id = 3` | Store s03: 899.69 ZREL net sales, 0 voids | Yes |
| `store_id = 4` | Store s04: 804.38 ZREL net sales, 0 voids | Yes |
| `store_id = 5` | Store s05: 771.10 ZREL net sales, 0 voids | Yes |
| `store_id = 6` | Store s06: 577.89 ZREL net sales, 0 voids | Yes |
| `store_id = 7` | Store s07: 701.98 ZREL net sales, 0 voids | Yes |
| `store_id = 8` | Store s08: 815.02 ZREL net sales, 0 voids | Yes |

## Reporting Caveats

- `pos_s02_z_reports` contains 6 records spanning 2026-08-01 through 2026-08-02; transactions after 2026-08-02 lack settled Z-reports.
- Enterprise tables show 46 `receipt_voids` and 26 `pos_voids_raw`, but daily flash summary tables reflect `void_count = 0` for all stores.
- Store 2 ticket count (255) differs from tender count (246), indicating split tenders or unpaid receipts.
- Gross revenue in `pos_s02_ticket_items` equals $2,256.50 across 530 items, exceeding ticket totals by $74.10 due to pre-tax discounts.