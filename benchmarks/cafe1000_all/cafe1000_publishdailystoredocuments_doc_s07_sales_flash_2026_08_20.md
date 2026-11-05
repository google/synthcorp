# Store s07 Daily Sales Flash Reference

Operational flash metrics for Store 7 (`store_id = 7`) and peer units derived from `view_daily_sales_flash_summary_2026_08_20` and POS reconciliations.

## Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Net sales finalized via register Z-reports in `pos_z_reports` |
| Void Count | Total voided transactions logged in `receipt_voids` and POS raw void records |
| Daily Sales Flash | Preliminary intra-day summary compiled across stores 1 through 8 |

## Metric Formulas and Thresholds

- **ZREL Net Sales** = SUM(`zrel_net_sales`) from `view_daily_sales_flash_summary_2026_08_20`; Store 7 equals $1,175.75 (system total $11,112.92 across 8 stores).
- **Void Count** = SUM(`void_count`) from `view_daily_sales_flash_summary_2026_08_20`; Store 7 equals 0 voids.
- **POS Ticket Total** = SUM(`total_amount`) in `pos_s07_tickets`; Store 7 cumulative totals are $17,037.96 across 1,599 tickets (average $10.66).
- **POS Tender Total** = SUM(`amount`) in `pos_s07_tenders`; Store 7 cumulative cleared tenders total $18,133.52 across 1,541 tenders.

## Status Encodings

| Stored Value | Meaning | Counts Toward Revenue |
| --- | --- | --- |
| `ZREL` | Register release record validated and closed | Yes |
| `COMPLETED` | Fully tendered transaction ticket | Yes |
| `VOID` | Cancelled line or ticket before tender capture | No |

## Reporting Caveats

- `pos_s07_z_reports` contains 38 records spanning 2026-08-01 to 2026-08-19; 2026-08-20 flash figures reside in `view_daily_sales_flash_summary_2026_08_20`.
- Store 7 operates under `America/Los_Angeles` timezone alignment for day-close cutoff.
- Tender collections ($18,133.52 across 1,541 rows) exceed ticket net sales ($17,037.96 across 1,599 rows) due to tips and tax distributions.
- All 8 stores in the daily flash table (`store_id` 1 to 8) report 0 voids for the 2026-08-20 reporting cycle.