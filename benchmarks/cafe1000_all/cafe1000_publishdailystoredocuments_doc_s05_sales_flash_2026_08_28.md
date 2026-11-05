# Store s05 Daily Sales Flash Reference

## Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Net revenue extracted from POS terminal Z-reports excluding tax and post-settlement refunds. |
| Daily Sales Flash | Daily revenue report compiled across 8 active stores (store_id 1 through 8). |
| POS Z-Report | End-of-day register balancing report; Store s05 logged 54 runs in `pos_s05_z_reports`. |
| Void Count | Total receipts cancelled prior to transaction tender completion. |

## Bespoke Metrics

- **Flash Net Sales** = `SUM(zrel_net_sales)` read from `view_daily_sales_flash_summary_*`; Store s05 evaluates to 1210.57.
- **Flash Void Count** = `SUM(void_count)` read from `view_daily_sales_flash_summary_*`; Store s05 evaluates to 0.
- **Average Ticket Size** = `pos_s05_tickets.gross_amount` ÷ `pos_s05_tickets.ticket_count` ($27,288.69 ÷ 2,322 tickets = $11.75).
- **Tender Variance** = `SUM(pos_s05_tenders.amount)` ($28,991.36 across 2,248 tenders) − `SUM(pos_s05_tickets.amount)` ($27,288.69 across 2,322 tickets).

## Status Encodings

| Stored value | Meaning | Counts toward net sales |
| --- | --- | --- |
| `ZREL` | POS Z-report released net revenue figure. | Yes |
| `VOID` | Cancelled receipt or uncommitted order item. | No |
| `CLOSED` | Balanced register drawer session in `pos_s05_z_reports` (54 runs). | Yes |

## Reporting Caveats

- Store s05 reports 1210.57 net sales and 0 voids, falling within the 8-store daily flash range of 1050.70 (Store 4) to 1685.49 (Store 2).
- POS baseline tables for Store s05 cover 2,322 tickets, 6,140 ticket items, and 54 Z-reports operating between 2026-08-01 and 2026-08-27.
- Total tender value in `pos_s05_tenders` ($28,991.36) exceeds ticket revenue ($27,288.69) due to tax reconciliation and drawer tips.
- Zero voids are captured in the s05 flash report despite 414 system-wide `receipt_voids` and 373 `pos_voids_raw` across the enterprise.