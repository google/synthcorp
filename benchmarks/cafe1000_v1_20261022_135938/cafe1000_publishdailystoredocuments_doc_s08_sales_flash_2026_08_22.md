# Store s08 Daily Sales Flash: Operational Reference

Operational flash reporting covering store revenue, voids, and register reconciliations across stores 1 through 8.

## Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Net revenue reported in `pos_z_reports` / flash views after line discounts and voids. |
| Total Void Count | Count of voided line transactions recorded in `receipt_voids` / `pos_voids_raw`. |
| Register Session | Shift drawer lifecycle in `register_sessions` matching physical POS terminals. |
| Daily Sales Flash | Same-day summary generated across corporate stores via `view_daily_sales_flash_summary_*`. |

## Bespoke Metric Formulas & Targets

- **Store Flash Net Sales** = SUM(`zrel_net_sales`) from daily store flash summaries (`view_daily_sales_flash_summary_2026_08_22`). Store 8 totals $998.13; Store 1 is $1,726.55; Store 2 is $1,798.90.
- **Store Flash Void Count** = SUM(`void_count`) per store; flash summary reports 0 across all 8 reporting stores.
- **Average Ticket Size** = SUM(`total_amount`) ÷ COUNT(`ticket_id`) from `pos_s08_tickets` ($20,866.41 ÷ 1,910 = $10.92).
- **Line Modifier Attach Rate** = COUNT(`modifier_id`) from `receipt_line_modifiers` (28,676 lines) ÷ COUNT(`receipt_lines`) (64,711 lines).

## Flash Summary Net Sales by Store

| Store ID | Stored ZREL Sales | Stored Void Count | Counts Toward Flash Total |
| --- | --- | --- | --- |
| `1` | $1,726.55 | 0 | Yes |
| `2` | $1,798.90 | 0 | Yes |
| `3` | $1,058.28 | 0 | Yes |
| `4` | $1,153.87 | 0 | Yes |
| `5` | $1,234.55 | 0 | Yes |
| `6` | $1,088.97 | 0 | Yes |
| `7` | $1,400.35 | 0 | Yes |
| `8` | $998.13 | 0 | Yes |

## Reporting Caveats

- `pos_s08_tickets` holds 1,910 tickets and 1,849 tenders ($22,275.28 gross tender); flash reports ZREL net of tax/discounts.
- POS Z-reports run across 42 sessions for Store 8 (`pos_s08_z_reports`) between 2026-08-01 and 2026-08-21.
- Global `receipt_voids` contains 330 rows system-wide, but daily flash summaries isolate end-of-day register z-voids which report 0 for the current snapshot.
- All 26 stores operate within the `America/Los_Angeles` timezone window.