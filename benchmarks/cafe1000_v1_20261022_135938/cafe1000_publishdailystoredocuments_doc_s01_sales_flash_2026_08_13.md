# Store s01 Daily Sales Flash Reference

Operational flash metrics cover 8 reporting stores across 1401 executed transactions through simulation timestamp 2026-08-13 15:30:00.

## Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Net sales recognized from completed POS transactions, excluding voids and taxes. |
| Void Count | Total count of voided line items or tickets registered before handover. |
| Flash Summary | Daily store-level operational aggregation sourced from POS Z-reports and tickets. |
| Register Reconciliation | End-of-day register drawer verification matching tenders against POS totals. |

## Bespoke Metrics

- **Store ZREL Net Sales**: SUM(`zrel_net_sales`) per `store_id`. For Store 1 (`store_id = 1`), target flash is $1,310.31; Store 2 is $1,295.89; Store 3 is $908.07; Store 4 is $790.94; Store 5 is $824.13; Store 6 is $989.91; Store 7 is $982.43; Store 8 is $986.71.
- **Store Flash Void Count**: SUM(`void_count`) per `store_id`, reading POS void registers. All 8 reporting stores currently flash 0 voids.
- **System Void Volume**: COUNT(`receipt_voids`) across all stores, totaling 195 rows system-wide (`pos_voids_raw` holds 169 rows).
- **POS Ticket Item Realization**: SUM(`pos_s01_tickets.amount`) = $16,049.92 across 1,562 tickets for Store s01.

## Store Flash Distribution

| Store ID | Stored Net Sales ($) | Void Count | Counts Toward Daily Flash |
| --- | --- | --- | --- |
| 1 | 1310.31 | 0 | Yes |
| 2 | 1295.89 | 0 | Yes |
| 3 | 908.07 | 0 | Yes |
| 4 | 790.94 | 0 | Yes |
| 5 | 824.13 | 0 | Yes |
| 6 | 989.91 | 0 | Yes |
| 7 | 982.43 | 0 | Yes |
| 8 | 986.71 | 0 | Yes |

## Reporting Caveats

- `pos_s01_z_reports` records 36 Z-reports spanning 2026-08-01 through 2026-08-12; unclosed shifts on 2026-08-13 flash preliminary net sales.
- Store s01 POS tenders ($17,162.14, 1,516 records) exceed ticket line totals ($16,516.40, 3,710 items) due to modifier charges and tips.
- Overall `receipt_voids` (195 rows) and `refunds` (24 rows, $104.00) are excluded from `zrel_net_sales`.
- Daily sales flash views (`view_daily_sales_flash_summary_YYYY_MM_DD`) track exactly 8 store rows daily.