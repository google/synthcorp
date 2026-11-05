# Store s02 Daily Sales Flash & Reconciliation Reference

## Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Reconciled register net sales extracted from terminal Z-reports post-discounts. |
| Daily Sales Flash | Intra-day and morning operational revenue summary across stores 1 through 8. |
| Void Count | Total cancelled transactions before session reconciliation from `pos_voids_raw`. |
| Z-Report | Terminal reconciliation snapshot stored in `pos_s02_z_reports` (42 rows total). |

## Metric Formulas & Thresholds

- **ZREL Net Sales** = `SUM(zrel_net_sales)` from `view_daily_sales_flash_summary_YYYY_MM_DD`; Store 2 baseline is 1556.20.
- **Total Void Count** = `COUNT(void_id)` from `pos_voids_raw` / `receipt_voids`; Store 2 flash value is 0.
- **Average Ticket Amount** = `SUM(ticket_total)` ÷ `COUNT(ticket_id)` from `pos_s02_tickets` ($17,944.55 ÷ 1,757 = $10.21).
- **Tender Realization** = `SUM(tender_amount)` from `pos_s02_tenders` ($18,967.70 across 1,686 records).

## Status Encodings

| Stored value | Meaning | Counts toward net sales |
| --- | --- | --- |
| `ZREL` | Register released and balanced daily transaction | Yes |
| `VOID` | Pre-settlement cancelled line or order (`pos_voids_raw`) | No |
| `REFUND` | Post-settlement return recorded in `refunds` (24 rows) | No |

## Store Daily Flash Benchmarks

| Store ID | Identifier | ZREL Net Sales ($) | Void Count |
| --- | --- | --- | --- |
| 1 | s01 | 1673.49 | 0 |
| 2 | s02 | 1556.20 | 0 |
| 3 | s03 | 893.78 | 0 |
| 4 | s04 | 900.88 | 0 |
| 5 | s05 | 863.72 | 0 |
| 6 | s06 | 1089.51 | 0 |
| 7 | s07 | 464.78 | 0 |
| 8 | s08 | 1159.27 | 0 |

## Reporting Caveats

- Store s02 ticket line items (`pos_s02_ticket_items`) sum to $18,502.75 across 4,131 rows, exceeding ticket net totals ($17,944.55) due to pre-discount gross prices.
- Flash report void count is 0 for the single-day flash, distinct from network-wide cumulative voids (225 in `receipt_voids`, 198 in `pos_voids_raw`).
- Operational window runs 2026-08-01 through 2026-08-14 in `America/Los_Angeles`; register cutoffs span 42 sessions in `pos_s02_z_reports`.
- Tender settlements ($18,967.70 across 1,686 tenders) include tips and tip pool splits ($19,207.07 chain-wide) not counted in ZREL net merchandise sales.