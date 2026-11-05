# Store s03 Daily Sales Flash Reference

Operational metrics and ZREL sales reconciliation for Store s03 (Store ID 3) and peer network stores.

## Terminology

| Term | Definition |
| --- | --- |
| ZREL | Z-Report Release; terminal net sales finalized upon end-of-day register closure. |
| Sales Flash | Intraday operational snapshot aggregating net sales and void counts across registers. |
| POS s03 | Point-of-sale partition for store 3 (`pos_s03_tickets`, `pos_s03_z_reports`). |
| Register Reconciliation | Cash drawer and tender balancing recorded in `register_reconciliations` (324 system rows). |

## Metrics

- **ZREL Net Sales** = `zrel_net_sales` column from `view_daily_sales_flash_summary_YYYY_MM_DD`. Store 3 baseline is $965.74 (network total $9,087.56 across 8 stores).
- **Void Count** = `void_count` column from flash views; reflects 0 voids for Store 3 on the reporting run.
- **Average Ticket Amount** = SUM(`pos_s03_tickets.total_amount`) ÷ COUNT(`pos_s03_tickets.ticket_id`) = $14,642.20 ÷ 1,373 = $10.66.
- **Average Item Value** = SUM(`pos_s03_ticket_items.amount`) ÷ COUNT(`pos_s03_ticket_items.item_id`) = $15,090.65 ÷ 3,366 = $4.48.

## Status Encodings

| Stored value | Meaning | Counts toward revenue |
| --- | --- | --- |
| `ZREL` | Reconciled POS register release | Yes |
| `VOID` | Cancelled transaction in `receipt_voids` (270 system rows) | No |
| `REFUND` | Settled customer return in `refunds` (32 system rows, $168.00) | No |

## Reporting Caveats

- `pos_s03_tickets` aggregates 1,373 tickets ($14,642.20) and 1,324 tenders ($15,564.77) over 2026-08-01 through 2026-08-17, whereas daily sales flash tables cover single calendar dates.
- Store 3 has exactly 34 rows in `pos_s03_z_reports`, reflecting two Z-reports per calendar day across the 17-day operational window.
- The flash record `void_count = 0` indicates zero voids during the flash window, despite 270 lifetime void records in `receipt_voids` and 238 in `pos_voids_raw`.
- Total daily flash net sales across all 8 stores is $9,087.56 (Store 1: $1,342.92, Store 2: $1,707.57, Store 3: $965.74, Store 4: $876.53, Store 5: $1,136.66, Store 6: $1,173.29, Store 7: $825.50, Store 8: $1,059.35).