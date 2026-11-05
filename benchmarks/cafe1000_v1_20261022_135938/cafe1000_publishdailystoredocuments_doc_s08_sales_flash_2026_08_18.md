# Store s08 Daily Sales Flash Reference

Operational revenue flash reporting for Store 8 (`pos_s08`) covering POS transactions, net sales, and register reconciliations through 2026-08-18 15:30:00.

## 1. Business Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Net revenue reported via POS terminal Z-reports (`pos_z_reports` / `pos_s08_z_reports`). |
| Void Count | Total line/ticket cancellations logged in `pos_voids_raw` or store void tables. |
| Flash Summary | Daily snapshot table (`view_daily_sales_flash_summary_YYYY_MM_DD`) covering stores 1–8. |
| Z-Report | End-of-day register balancing record from `pos_z_reports` reconciling terminal tenders. |

## 2. Bespoke Metric Formulas

- **Flash Net Sales** = SUM(`zrel_net_sales`) across active store targets. Store 8 flash target is 1059.35 (total flash baseline across stores 1–8 is 9,084.56).
- **Store Void Total** = COUNT(`pos_voids_raw.id`) or SUM(`pos_void_count`); flash benchmark for Store 8 reports 0 voids.
- **Store Ticket Average** = SUM(`pos_s08_tickets.total_amount`) / COUNT(`pos_s08_tickets.ticket_id`); Store 8 average ticket is $10.48 on 1,527 tickets ($16,002.27 gross).
- **Tender Balancing Variance** = SUM(`pos_s08_tenders.amount`) − SUM(`pos_s08_tickets.total_amount`); Store 8 tenders total $17,113.32 across 1,476 records.

## 3. Store Flash Summary Baseline

| Store ID | Stored `zrel_net_sales` | Stored `void_count` | Counts in Flash Total |
| --- | --- | --- | --- |
| 1 | 1342.92 | 0 | Yes |
| 2 | 1707.57 | 0 | Yes |
| 3 | 965.74 | 0 | Yes |
| 4 | 876.53 | 0 | Yes |
| 5 | 1136.66 | 0 | Yes |
| 6 | 1173.29 | 0 | Yes |
| 7 | 825.50 | 0 | Yes |
| 8 | 1059.35 | 0 | Yes |

## 4. Reporting Caveats

- `pos_s08_z_reports` contains 34 records spanning 2026-08-01 to 2026-08-17; reports generated on 2026-08-18 reflect intraday flash numbers.
- Item lines (`pos_s08_ticket_items`: 3,686 rows, $16,505.20) exclude modifiers recorded separately in `pos_modifiers_raw`.
- Franchise daily reports (`franchise_daily_sales_reports`) contain 204 records ($11,868.00) and do not directly merge into corporate POS flash views.
- Network sync discrepancies: 8 logged sync errors exist in `pos_sync_errors`; unbatched register sessions require fallback to `register_reconciliations`.