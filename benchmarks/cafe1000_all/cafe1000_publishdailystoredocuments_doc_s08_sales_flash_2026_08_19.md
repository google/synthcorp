# Store s08 Daily Sales Flash & Reconciliation Reference

## Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Released net sales amount from register closing summaries (`zrel_net_sales` in `pos_z_reports` / flash views). |
| Void Count | Sum of transaction cancellation events tallied in `receipt_voids` or `pos_voids_raw`. |
| Flash Summary | Daily store-level intake published to `view_daily_sales_flash_summary_*` tables (8 store rows per date). |
| Register Reconciliation | Daily terminal drawer balancing entry captured in `register_reconciliations`. |

## Metric Formulas and Thresholds

- **ZREL Net Sales** = SUM(`zrel_net_sales`) from `pos_z_reports`; Store 8 flash target is $1,136.80.
- **Void Count** = COUNT(`void_id`) from `receipt_voids` / `pos_voids_raw`; threshold is 0 for all stores in the daily flash payload.
- **Average Store Ticket** = SUM(`gross_amount`) ÷ COUNT(`ticket_id`) from `pos_s08_tickets`; Store 8 cumulative operational value is $10.56 ($17,098.27 across 1,619 tickets).
- **Tendered Revenue** = SUM(`tender_amount`) from `pos_s08_tenders`; Store 8 cumulatively totals $18,262.80 across 1,566 tenders (average $11.66).

## Status and Report Encodings

| Stored Value | Meaning | Counts Toward Flash Revenue |
| --- | --- | --- |
| `ZREL` | POS Z-report released net sales total | Yes |
| `VOID` | Cancelled line item or invalidated receipt (`receipt_voids` = 286 rows) | No |
| `CLOSED` | Balanced register session in `register_reconciliations` (342 total rows) | Yes |

## Reporting Caveats

- Daily flash payload covers stores 1–8: s01 ($1,512.43), s02 ($1,437.13), s03 ($954.04), s04 ($894.99), s05 ($1,130.53), s06 ($1,147.75), s07 ($1,017.34), s08 ($1,136.80), each with `void_count = 0`.
- Store s08 Z-reports (`pos_s08_z_reports`) comprise 36 records spanning operational dates 2026-08-01 through 2026-08-18.
- Flash reporting isolates single-day slices; cumulative `pos_s08_ticket_items` contains 3,928 items totaling $17,623.40 (average $4.49).
- All timestamps reflect simulation state through 2026-08-19 15:30:00.