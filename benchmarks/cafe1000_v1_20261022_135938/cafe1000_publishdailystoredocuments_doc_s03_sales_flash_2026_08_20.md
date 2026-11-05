# Store s03 Daily Sales Flash Reference

## Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Realized register net sales revenue after line discounts, excluding tax and voided lines. |
| Daily Sales Flash | Rapid end-of-day register summary sourced from `view_daily_sales_flash_summary_*`. |
| Void Count | Total number of cancelled transaction tickets logged during register sessions. |

## Metrics and Formulas

- **Store s03 Flash Net Sales** = `zrel_net_sales` WHERE `store_id = 3`; evaluates to $1,160.67.
- **Store Flash Void Count** = SUM(`void_count`); evaluates to 0 for Store 3 and 0 across all 8 reporting stores.
- **Combined Network Flash Sales** = SUM(`zrel_net_sales`) across stores 1 through 8; evaluates to $11,112.92.
- **Store s03 Ticket Gross Revenue** = SUM(`pos_s03_tickets.total_amount`); equals $16,597.08 across 1,545 tickets (average ticket $10.74).

## Status Encodings

| Stored Value | Meaning | Counts Toward Net Sales |
| --- | --- | --- |
| `ZREL` | Realized sales transaction cleared at register close | Yes |
| `VOID` | Cancelled or voided ticket recorded in `receipt_voids` | No |
| `REFUND` | Processed transaction reversal recorded in `refunds` | No |

## Reporting Caveats

- Store 3 (`store_id = 3`) reports $1,160.67 in flash sales and 0 voids; full POS history contains 38 Z-reports in `pos_s03_z_reports` spanning 2026-08-01 through 2026-08-19.
- The flash dataset records 0 voids across all 8 reporting stores, whereas lifetime tables contain 302 `receipt_voids` and 268 `pos_voids_raw`.
- For Store s03, `pos_s03_ticket_items` records $17,087.75 across 3,802 items, differing from `pos_s03_tenders` ($17,647.81 across 1,491 tenders) due to sales tax and tip reconciliations.
- Open register sessions from `register_sessions` (360 rows) require balancing against `cash_drawer_counts` (360 rows) and `register_reconciliations` (360 rows) before final flash lock.