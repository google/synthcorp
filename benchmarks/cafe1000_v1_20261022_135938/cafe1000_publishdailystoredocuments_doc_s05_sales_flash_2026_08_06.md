# Store s05 Daily Sales Flash and Reconciliation Reference

## Terminology

| Term | Definition |
| --- | --- |
| ZREL | Z-Report Electronic Ledger net revenue extracted from POS daily closure records (`pos_z_reports`). |
| Void Count | Total cancelled transactions prior to settlement, tracked in `receipt_voids` and `pos_voids_raw`. |
| Register Reconciliation | Balancing session verifying tender vs. physical counts in `register_reconciliations` (108 total rows). |
| Sales Flash | Daily preliminary revenue view populated in `view_daily_sales_flash_summary_*` for active stores 1–8. |

## Bespoke Metric Formulas

- **ZREL Net Sales** = SUM(`net_sales`) from `pos_z_reports`; Store 5 reports $796.30 in the daily flash.
- **Void Count** = COUNT(`void_id`) from `receipt_voids` where `store_id = 5`; Store 5 flash reports 0 voids (system-wide: 90 `receipt_voids`, 70 `pos_voids_raw`).
- **Store Average Ticket** = SUM(`total_amount`) ÷ COUNT(`ticket_id`) from `pos_s05_tickets`; evaluates to $3,894.32 ÷ 428 tickets = $9.10.
- **Tender Variance** = SUM(`tender_amount`) from `pos_s05_tenders` ($4,146.90 across 413 rows) − SUM(`total_amount`) from `pos_s05_tickets` ($3,894.32 across 428 rows) = +$252.58.

## Status Encodings

| Stored value | Meaning | Counts toward flash |
| --- | --- | --- |
| `ZREL` | Closed and balanced register batch from `pos_z_reports` | Yes |
| `VOID` | Cancelled line or ticket; tracked in `void_count` | No |
| `CLOSED` | Balanced register session in `register_reconciliations` | Yes |

## Reporting Caveats

- Daily flash captures 8 operational stores (Store 1: $1,327.84, Store 2: $1,048.90, Store 3: $663.27, Store 4: $860.96, Store 5: $796.30, Store 6: $582.89, Store 7: $744.50, Store 8: $655.06) out of 20 system stores.
- Store 5 operational records in `pos_s05_z_reports` (10 rows) span 2026-08-01 through 2026-08-05; 2026-08-06 is intra-day and incomplete as of 2026-08-06 15:30:00.
- All 8 reporting stores record `void_count = 0` in the daily flash snapshot despite 90 historical `receipt_voids` across the network.
- Total tender receipts for s05 ($4,146.90, 413 rows) exceed ticket item sales ($4,010.75, 947 rows) and ticket net totals ($3,894.32) due to tips and line adjustments.