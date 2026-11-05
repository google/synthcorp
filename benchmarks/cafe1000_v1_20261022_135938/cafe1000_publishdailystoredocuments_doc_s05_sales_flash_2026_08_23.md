# Store s05 Daily Sales Flash Reference

## Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Net realized sales revenue from POS tickets, excluding sales tax and voided lines. |
| Sales Flash | Daily intraday revenue reporting extracted across active retail stores prior to GL close. |
| Void Count | Sum of cancelled items or tickets logged prior to tender processing (`void_count`). |
| Z-Report | Daily POS closing audit record generated per terminal (`pos_s05_z_reports`). |

## Bespoke Metric Formulas

- **Flash Net Sales** = `SUM(zrel_net_sales)` by `store_id`; Store 5 reports $1,379.38 within the 8-store network total of $10,709.43.
- **Store Void Rate** = `SUM(void_count)` ÷ total tickets; Store 5 records 0 voids against 1,885 historical operational tickets.
- **Average Ticket Size** = Gross amount ÷ volume; historical baseline for Store 5 (`pos_s05_tickets`) is $11.25 across $21,205.78 gross revenue.

## Status Encodings

| Stored Value | Meaning | Counts |
| --- | --- | --- |
| `ZREL` | Realized net sales tendered and confirmed in POS batch. | Yes |
| `VOID` | Pre-settlement line item or ticket cancellation (`pos_voids_raw`). | No |
| `REFUND` | Post-tender return transaction (`refunds`). | No |
| `CLOSED` | Register session closed with completed terminal Z-report. | N/A |

## Reporting Caveats

- Store 5 daily sales flash reports $1,379.38 with `void_count = 0`; all 8 reporting stores in the flash batch logged 0 voids.
- Store s05 operational POS data totals 1,885 tickets, 4,804 ticket items ($21,794.10), 1,826 tenders ($22,534.82), and 44 Z-reports between 2026-08-01 and 2026-08-22.
- Intraday flash views (`view_daily_sales_flash_summary_2026_08_01` through `2026_08_23`) cover exactly 8 store rows and exclude wholesale orderlines (`wholesale_orders`).
- Delivery partner orders (`dd_orders`, `ue_orders`) and catering orders are reconciled through external clearing tables and do not enter POS store flash totals directly.