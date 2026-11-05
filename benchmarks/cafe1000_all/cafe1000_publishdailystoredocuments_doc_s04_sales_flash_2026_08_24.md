# Store s04 Daily Sales Flash Reference

## Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Net revenue recognized from completed transactions excluding post-voids and line discounts. |
| Void Count | Sum of cancelled tickets and line voids tracked in `pos_voids_raw` and POS logs. |
| Daily Sales Flash | Daily snapshot across 8 operational stores materialized in `view_daily_sales_flash_summary_*`. |
| Z-Report | POS end-of-day register closure record stored in `pos_s04_z_reports` (46 rows, 2026-08-01 to 2026-08-23). |

## Bespoke Metric Formulas

- **ZREL Net Sales** = SUM(`pos_ticket_items_raw.line_total`) − SUM(`pos_discounts_raw.amount`) for status `ZREL`; store 4 (`s04`) reports $881.29.
- **Store Void Count** = COUNT(`pos_voids_raw.ticket_id`); store 4 registers 0 voids for the reporting flash.
- **Average Ticket Value** = `pos_s04_tickets.gross_amount` ÷ COUNT(`pos_s04_tickets.ticket_id`); averages $11.28 across 1,925 tickets ($21,710.52 total).
- **Tender Reconciliation Variance** = SUM(`pos_s04_tenders.amount`) ($22,972.19 across 1,845 records) − SUM(`pos_s04_tickets.gross_amount`) ($21,710.52).

## Status Encodings

| Stored value | Meaning | Counts toward sales |
| --- | --- | --- |
| `ZREL` | Revenue-relevant completed POS ticket. | Yes |
| `VOID` | Voided transaction logged prior to tender settlement. | No |
| `REFUND` | Post-settlement return tracked in `refunds` (48 rows network-wide). | No |

## Store Flash Baseline

| Store ID | Store Code | ZREL Net Sales ($) | Void Count |
| --- | --- | --- | --- |
| 1 | `s01` | 1514.03 | 0 |
| 2 | `s02` | 1568.35 | 0 |
| 3 | `s03` | 1018.81 | 0 |
| 4 | `s04` | 881.29 | 0 |
| 5 | `s05` | 1014.66 | 0 |
| 6 | `s06` | 1123.05 | 0 |
| 7 | `s07` | 1167.92 | 0 |
| 8 | `s08` | 975.33 | 0 |

## Reporting Caveats

- `view_daily_sales_flash_summary_*` tables contain exactly 8 store rows per partition date.
- Store 4 item-level charges sum to $22,363.80 across 4,945 rows in `pos_s04_ticket_items` prior to header discounting.
- Total network-wide void events (`receipt_voids`: 358 rows, `pos_voids_raw`: 321 rows) are excluded from `zrel_net_sales`.
- Check `pos_sync_errors` (11 rows) when daily POS z-reports fail to balance against card processor batch totals.