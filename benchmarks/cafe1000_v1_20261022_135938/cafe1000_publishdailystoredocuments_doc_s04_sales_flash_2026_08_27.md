# Store s04 Daily Sales Flash Reference

Operational snapshot for store 4 (`store_id = 4`) and network daily flash reporting covering 8 stores from POS Z-report extractions and register reconciliations.

## Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Net sales finalized via register end-of-day Z-report clearing (`pos_z_reports`). |
| Void Count | Total line or ticket cancellations recorded before tender close (`receipt_voids`, `pos_voids_raw`). |
| Register Session | Shift drawer lifecycle in `register_sessions` closed out by `register_reconciliations`. |
| Daily Sales Flash | Preliminary operational revenue extraction published in `view_daily_sales_flash_summary_YYYY_MM_DD`. |

## Metric Formulas and Thresholds

- **Store ZREL Net Sales** = `SUM(zrel_net_sales)` from `view_daily_sales_flash_summary_*`; Store 4 flash value is `$1083.50` (network flash total across stores 1–8 is `$10279.75`).
- **Store Void Count** = `COUNT(void_id)` from `receipt_voids` or `pos_voids_raw`; Store 4 flash reports `0` voids.
- **Ticket Gross Variance** = `SUM(gross_amount)` in `pos_s04_tickets` (`$24992.75` across 2,162 tickets) minus `SUM(amount)` in `pos_s04_tenders` (`$26419.51` across 2,069 tenders).
- **Z-Report Closure Threshold** = Exactly 2 Z-reports expected per day per store register; Store 4 contains 52 Z-reports across the 26-day operational window (2026-08-01 through 2026-08-26).

## Status Encodings

| Stored value | Meaning | Counts toward net sales |
| --- | --- | --- |
| `ZREL` | Reconciled sales finalized by Z-report closure | Yes |
| `COMPLETED` | Fully tendered transaction ticket in `pos_tickets_raw` | Yes |
| `VOID` | Voided pre-tender transaction line in `pos_voids_raw` | No |
| `REFUND` | Customer post-tender reversal in `refunds` | No |

## Reporting Caveats

- `pos_s04_z_reports` and `pos_export_batches` span 2026-08-01 through 2026-08-26; 2026-08-27 records remain unclosed until end-of-day register polling.
- Store 4 tender total (`$26419.51`) exceeds raw ticket items total (`$25747.60` across 5,669 lines) due to tips and modifier line add-ons.
- Network daily flash summary views contain exactly 8 store rows per date partition (`view_daily_sales_flash_summary_2026_08_01` through `2026_08_27`).