# Store s06 Daily Sales Flash Reference

Operational revenue flash metrics and register reconciliation rules for store s06 and regional peer locations.

## Terminology

| Term | Definition |
| --- | --- |
| Flash Net Sales | Daily net sales reported via POS Z-reports and daily flash summaries before final GL close. |
| ZREL Net Sales | Net sales derived from Z-report register reconciliations (`pos_s06_z_reports`). |
| Void Count | Total line or ticket void events recorded during daily register sessions (`void_count`). |
| Reconciliation | Validation of register sessions against cash drawer counts and terminal totals. |

## Bespoke Metric Formulas & Thresholds

- **ZREL Net Sales** = SUM(`zrel_net_sales`) across active stores. Store 6 (s06) posted $1,173.29.
- **Void Count** = SUM(`void_count`). Baseline flash reporting captures 0 voids across stores 1 through 8.
- **Store Flash Net Sales Benchmark** = Regional daily total across stores 1–8 is $9,087.56 across 8 stores.

## Daily Flash Sales by Store

| Store ID | Stored ZREL Net Sales | Void Count | Included in Flash |
| --- | --- | --- | --- |
| 1 | $1,342.92 | 0 | Yes |
| 2 | $1,707.57 | 0 | Yes |
| 3 | $965.74 | 0 | Yes |
| 4 | $876.53 | 0 | Yes |
| 5 | $1,136.66 | 0 | Yes |
| 6 | $1,173.29 | 0 | Yes |
| 7 | $825.50 | 0 | Yes |
| 8 | $1,059.35 | 0 | Yes |

## Reporting Caveats

- Store s06 (`pos_s06_tickets`) tracks 1,436 raw tickets, 3,512 ticket items, 1,386 tenders, and 34 Z-reports for 2026-08-01 through 2026-08-17.
- Flash summaries evaluate `pos_z_reports` containing 288 records ($137,287.47 gross amount); unclosed register sessions are omitted.
- Void count in flash views reflects completed register session voids; unprocessed line voids remain in `pos_voids_raw` (238 rows).
- Reconciliations require cross-referencing `register_reconciliations` (324 rows) against `cash_drawer_counts` (324 rows).