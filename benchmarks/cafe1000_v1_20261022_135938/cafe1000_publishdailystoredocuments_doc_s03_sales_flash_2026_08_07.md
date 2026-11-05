# Store s03 Daily Sales Flash Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| ZREL | POS Z-report released net revenue figure extracted per store business day. |
| Daily Sales Flash | Rapid-reporting view (`view_daily_sales_flash_summary_*`) aggregating daily ZREL sales and voids. |
| Register Reconciliation | Balancing session tender totals against physical drawer counts in `register_reconciliations`. |

## 2. Bespoke Metrics

- **ZREL Net Sales** = SUM(`net_amount`) from POS Z-reports (`pos_s03_z_reports`, `pos_z_reports`).
- **Void Count** = COUNT(`void_id`) from POS void logs (`pos_voids_raw`, `receipt_voids`).
- **Average Ticket Amount** = SUM(`total_amount`) / COUNT(`ticket_id`) from `pos_s03_tickets` ($4,451.96 / 479 = $9.29).

## 3. Status Encodings

| Stored value | Meaning | Counts toward net sales |
| --- | --- | --- |
| `ZREL` | Reconciled register end-of-day sales | Yes |
| `VOID` | Cancelled transaction or line item | No |

## 4. Daily Sales Flash Table

| Store ID | Stored ZREL Net Sales ($) | Void Count |
| --- | --- | --- |
| 1 | 1,197.95 | 0 |
| 2 | 1,242.65 | 0 |
| 3 (Store s03) | 721.79 | 0 |
| 4 | 817.99 | 0 |
| 5 | 729.47 | 0 |
| 6 | 753.02 | 0 |
| 7 | 699.58 | 0 |
| 8 | 1,085.01 | 0 |

## 5. Reporting Caveats

- Store s03 operational tables hold 479 tickets ($4,451.96) and 12 Z-reports across 2026-08-01 to 2026-08-06; the flash snapshot reflects single-day reporting ($721.79).
- Total `void_count` is 0 across all 8 stores in the flash extract despite 106 system-wide `receipt_voids` and 85 `pos_voids_raw`.
- For Store s03, `pos_s03_tenders` total ($4,731.35 across 458 records) exceeds ticket totals ($4,451.96) due to non-ticket tender reconciliations.
- POS Z-reports (`pos_s03_z_reports`, `pos_z_reports`) terminate on 2026-08-06, while flash views exist through 2026-08-07.