# Store s05 Daily Sales Flash Reference

Operational revenue flash and register reconciliation metrics across corporate store locations, focusing on Store 5 (`store_id = 5`) within the 2026-08-01 to 2026-08-05 simulation period.

## 1. Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Net sales extracted from daily register closeout Z-reports (`pos_z_reports`). |
| Flash Void | Line or ticket cancellation captured during active register sessions prior to tender completion. |
| Z-Report | Final end-of-day register balancing record generated per physical terminal. |
| Drawer Variance | Difference between counted drawer cash (`cash_drawer_counts`) and expected system totals. |

## 2. Metric Formulas and Thresholds

- **ZREL Net Sales** = `SUM(pos_z_reports.net_sales)` (or tender-adjusted gross sales minus voids/discounts). For store 5, daily flash net sales is 760.45 (network range across stores 1–8: 637.18 to 1,206.95).
- **Void Count** = `COUNT(receipt_voids.void_id)` or `COUNT(pos_voids_raw.void_id)`. Flash reports reflect 0 voids across all 8 reporting stores during the flash window.
- **Average Ticket Size** = `pos_s05_tickets.total_amount` ÷ `COUNT(pos_s05_tickets.ticket_id)`. Store 5 average ticket is $9.18 across 341 tickets ($3,130.87 gross amount).
- **Item Average Price** = `pos_s05_ticket_items.item_amount` ÷ `COUNT(pos_s05_ticket_items.item_id)`. Store 5 averages $4.23 over 762 line items ($3,224.00 gross).

## 3. Status Encodings

| Stored Value | Meaning | Counts Toward Flash Sales |
| --- | --- | --- |
| `ZREL` | Released register Z-report daily closing summary | Yes |
| `CLOSED` | Balanced register reconciliation session (`register_reconciliations`) | Yes |
| `VOID` | Cancelled pre-tender or post-tender transaction | No |
| `REFUND` | Settled return transaction (`refunds`, 8 records total, $24.00) | No |

## 4. Reporting Caveats

- `pos_s05_z_reports` contains 8 closed session runs covering 2026-08-01 through 2026-08-04; data for 2026-08-05 remains open until terminal closeout.
- While system-wide `receipt_voids` has 75 rows and `pos_voids_raw` has 55 rows, the flash summary snapshot aggregates `void_count = 0` for all stores 1 through 8.
- Tender settlements (`pos_s05_tenders`: 327 rows, $3,321.80) exceed ticket subtotal figures due to included tips and sales tax.
- Corporate daily sales summaries (`daily_sales_summary`) include 40 rows across 5 active calendar days (2026-08-01 through 2026-08-05).