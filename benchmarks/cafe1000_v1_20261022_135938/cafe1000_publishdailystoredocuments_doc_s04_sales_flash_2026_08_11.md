# Store s04 Daily Sales Flash Reference

## Terminology

| Term | Definition |
| --- | --- |
| Daily Sales Flash | Rapid intraday/daily reporting snapshot derived from `view_daily_sales_flash_summary_*` views and register reconciliations. |
| ZREL Net Sales | Net revenue recognized from register sales after line discounts, excluding voided transactions. |
| Total Void Count | Count of voided line items or tickets recorded in POS audits (`receipt_voids` / `pos_voids_raw`). |
| Register Reconciliation | Daily balancing event recorded in `register_reconciliations` across open `register_sessions`. |

## Metrics & Formulas

- **Store ZREL Net Sales** = `SUM(zrel_net_sales)` aggregated per `store_id`. For Store 4 (`store_id = 4`), ground-truth flash net sales is exactly 858.73.
- **Store Flash Void Count** = `SUM(void_count)` from the daily sales flash feed. Across stores 1 through 8 in the flash feed, `void_count = 0`.
- **Network Flash Sales Total** = Sum across all 8 reporting flash stores (`store_id` 1–8: 1485.68 + 1471.53 + 1111.10 + 858.73 + 1065.28 + 1068.03 + 1047.77 + 1011.83) = 9,119.95.
- **Store s04 Cumulative POS Gross** = `SUM(pos_s04_tickets.amount)` across 864 tickets totaling $8,808.18 (average ticket $10.19; 818 tenders totaling $9,248.11).

## Status Encodings

| Stored value | Meaning | Counts in ZREL Net Sales |
| --- | --- | --- |
| `ZREL` | Standard release sales line eligible for flash revenue. | Yes |
| `receipt_voids` | Cancelled order before cash reconciliation (166 total rows logged). | No |
| `refunds` | Processed return transactions (16 records totaling $72.00). | No |

## Reporting Caveats

- Store 4 (`pos_s04_tickets`) contains 864 tickets and 2,050 ticket items, but its single-day flash net sales is strictly 858.73 with 0 flash voids.
- Raw POS export archives cover 2026-08-01 through 2026-08-10 across 173 `pos_z_reports` ($77,083.00), while `pos_s04_z_reports` contains 20 records.
- Do not combine `receipt_voids` (166 rows) with `pos_voids_raw` (146 rows); the sales flash explicitly isolates completed net transactions.
- Daily flash views exist for dates 2026-08-01 through 2026-08-11 with exactly 8 store rows per daily flash summary view.