# Store s02 Daily Sales Flash Reference

## Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Revenue total aggregated from register Z-reports in `pos_z_reports` / `pos_s02_z_reports`. |
| Flash Summary | Daily store snapshot derived from `view_daily_sales_flash_summary_2026_08_04`. |
| Void Count | Sum of invalidated transactions tracked in `receipt_voids` and `pos_voids_raw`. |
| Register Reconciliation | Session balance records tracked in `register_reconciliations` (72 rows across 18 registers). |

## Metric Formulas and Thresholds

- **ZREL Net Sales** = SUM(`net_sales`) from `pos_s02_z_reports`; Store 2 yields $1,013.13 (Store 1: $1,079.17, Store 3: $548.83, Store 4: $757.80, Store 5: $827.38, Store 6: $821.73, Store 7: $801.35, Store 8: $681.91).
- **Total Void Count** = COUNT(`void_id`) from `receipt_voids` (60 rows) / `pos_voids_raw` (41 rows); flash reports calculate 0 for Store 2 and all other reporting stores.
- **Ticket Average** = SUM(`total_amount`) ÷ COUNT(`ticket_id`) from `pos_s02_tickets`; Store 2 records $8.74 across 372 tickets ($3,253.04 gross).
- **Item Average** = SUM(`extended_amount`) ÷ COUNT(`item_id`) from `pos_s02_ticket_items`; Store 2 records $4.28 across 785 items ($3,360.50 gross).

## Status Encodings

| Stored Value | Meaning | Counts Toward Flash Sales |
| --- | --- | --- |
| `ZREL` | POS Z-report released net total from register close | Yes |
| `CLOSED` | Register session closed and reconciled in `register_reconciliations` | Yes |
| `VOID` | Cancelled order line logged in `pos_voids_raw` | No |
| `REFUND` | Settled return logged in `refunds` (8 rows, $24.00) | No |

## Reporting Caveats

- Flash figures reflect 9 `pos_s02_z_reports` covering 2026-08-01 through 2026-08-03; simulation runs through 2026-08-04 15:30:00.
- Store 2 tenders (`pos_s02_tenders`) sum to $3,489.80 across 360 rows, exceeding ticket gross sales of $3,253.04.
- Flash void count evaluates to 0 despite 60 system-wide rows in `receipt_voids` and 41 rows in `pos_voids_raw`.
- POS export batches (`pos_export_batches`) contain 24 records limited to the operational window 2026-08-01 to 2026-08-03.