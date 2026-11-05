# Store s06 Daily Sales Flash Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Net sales aggregate derived from register Z-reports and daily flash reconciliations. |
| Void Count | Total voided line items or transactions logged in register audit trails. |
| Register Reconciliation | Day-end register session audit recorded in `register_reconciliations` (216 rows total). |
| Flash Summary | Intra-day sales performance view across company stores 1 through 8. |

## 2. Bespoke Metric Formulas and Thresholds

- **Store s06 Flash Net Sales** = `zrel_net_sales` value of 1021.79 reported in `view_daily_sales_flash_summary_2026_08_12` for `store_id = 6`.
- **Store s06 Flash Void Count** = COUNT(`receipt_voids`) or flash `void_count` column, reading 0 for store 6 on the flash run.
- **Store s06 Ticket Average** = SUM(`pos_s06_tickets.gross_amount`) ÷ COUNT(`pos_s06_tickets.ticket_id`), yielding $10.04 across 915 records ($9,184.51 total).
- **POS Item Revenue Ratio** = SUM(`pos_s06_ticket_items.amount`) ÷ COUNT(`pos_s06_ticket_items.item_id`), averaging $4.44 across 2,134 lines ($9,473.80 total).

## 3. Status and Category Encodings

| Stored value | Meaning | Counts |
| --- | --- | --- |
| `ZREL` | Z-report released net sales total. | Yes |
| `VOID` | Cancelled register ticket or line item in `receipt_voids`. | No |
| `REFUND` | Customer refund entry in `refunds` (24 rows, $104.00 gross). | No |
| `CLOSED` | Balanced session in `register_reconciliations` (216 records). | Yes |

## 4. Reporting Caveats

- Flash figures are point-in-time: Store 6 reports 1021.79 `zrel_net_sales` and 0 voids, while the 8-store network flash total is 8,573.59.
- POS archive data in `pos_s06_z_reports` covers 22 operational reports spanning 2026-08-01 through 2026-08-11.
- Tender settlements in `pos_s06_tenders` total 884 records ($9,729.99), which includes tax and non-sales tender receipts not counted in ZREL net sales.
- Cross-store void counts in the daily flash table are 0 for all stores (1–8), whereas the historical database contains 181 total `receipt_voids` records.