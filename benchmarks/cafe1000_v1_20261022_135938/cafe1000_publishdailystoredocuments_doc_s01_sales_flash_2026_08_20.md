# Store s01 Daily Sales Flash Reference

## Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Terminal net sales released from closed Z-reports, net of tax and line discounts. |
| Void Count | Total voided transactions or line items logged before drawer reconciliation. |
| Flash Summary | Daily store rollup stored in `view_daily_sales_flash_summary_YYYY_MM_DD`. |
| Register Reconciliation | Shift-end cash drawer balancing recorded in `register_reconciliations` (360 rows). |

## Bespoke Metrics

- **ZREL Net Sales** = SUM(`zrel_net_sales`) from POS terminal Z-reports; Store 1 reported $2,150.81, leading the 8-store daily flash total of $11,112.92.
- **Flash Void Count** = SUM(`void_count`) from daily store flash; all 8 reporting stores recorded 0 voids (cumulative database has 302 rows in `receipt_voids`).
- **Store Flash Average Net Sales** = SUM(`zrel_net_sales`) ÷ 8 stores = $1,389.12 across stores 1 through 8.

## Status Encodings

| Stored value | Meaning | Counts |
| --- | --- | --- |
| `ZREL` | Released net sales from finalized Z-report; included in daily sales flash. | Yes |
| `CLOSED` | Reconciled register shift session in `register_reconciliations`. | Yes |
| `VOID` | Cancelled line or order in `receipt_voids` (302 rows); excluded from net sales. | No |

## Reporting Caveats

- Daily flash net sales by store: Store 1 ($2,150.81), Store 2 ($1,897.86), Store 3 ($1,160.67), Store 4 ($1,182.83), Store 5 ($1,299.07), Store 6 ($929.11), Store 7 ($1,175.75), Store 8 ($1,316.82); all report `void_count` = 0.
- Store 1 historical POS activity in `pos_s01_tickets` contains 2,448 tickets ($26,479.66 gross, average ticket $10.82) across 57 Z-reports in `pos_s01_z_reports` (2026-08-01 to 2026-08-19).
- Total tenders for Store 1 (`pos_s01_tenders`: 2,372 records, $28,220.89) exceed ticket sales due to tip allocations and cash tender adjustments.
- As of simulation timestamp 2026-08-20 15:30:00, intraday register sessions remain open and do not post to Z-report aggregates until end-of-day closure.