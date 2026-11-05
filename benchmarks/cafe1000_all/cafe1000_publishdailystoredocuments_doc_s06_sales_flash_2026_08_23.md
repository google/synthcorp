# Store s06 Daily Sales Flash Reference

## Terminology

| Term | Definition |
| --- | --- |
| ZREL | POS Z-report released net sales status indicating reconciled register close. |
| Sales Flash | Daily revenue report compiled per store from POS register reconciliations. |
| Void Count | Total number of void transactions recorded within the reporting cycle. |

## Bespoke Metrics & Thresholds

- **ZREL Net Sales** = SUM(`zrel_net_sales`) aggregated per `store_id`; Store 6 records 1174.12, Store 1 is 1728.65, Store 2 is 1815.30.
- **Total Void Count** = SUM(`void_count`); evaluated to 0 for all 8 reported stores (`store_id` 1 through 8).
- **Store s06 POS Ticket Volume** = COUNT(`ticket_id`) from `pos_s06_tickets` (1,848 tickets totaling $20,976.93 gross revenue).
- **Z-Report Reconciliation Limit** = 44 `pos_s06_z_reports` spanning 2026-08-01 to 2026-08-22; discrepancies must not exceed $0.00.

## Status Encodings

| Stored value | Meaning | Counts toward net sales |
| --- | --- | --- |
| `ZREL` | Register closed and released in flash reporting | Yes |
| `VOID` | Voided transaction or cancelled ticket | No |

## Reporting Caveats

- Store 6 (`store_id`: 6) flash net sales is strictly 1174.12 with `void_count` of 0 across 44 Z-reports.
- Network flash covers 8 stores: store 1 (1728.65), 2 (1815.30), 3 (1389.01), 4 (1113.60), 5 (1379.38), 6 (1174.12), 7 (1111.72), and 8 (997.65).
- All 8 stores report `void_count` = 0 in the current flash extract, despite 345 historical rows in `receipt_voids`.
- Tender gross revenue for Store 6 (`pos_s06_tenders`: 1,785 rows, $22,350.95) exceeds ticket gross revenue ($20,976.93) due to tip and tax reconciliation.