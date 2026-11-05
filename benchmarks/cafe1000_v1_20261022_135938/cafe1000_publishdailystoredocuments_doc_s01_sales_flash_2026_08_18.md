# Store s01 Daily Sales Flash Reference

Operational revenue flash for Store s01 (`store_id = 1`) and network flash reconciliations across stores 1 through 8.

## Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Net revenue recognized from register tickets settling with status `ZREL`. |
| Daily Sales Flash | Unaudited daily snapshot aggregated from `pos_z_reports` and store POS tables. |
| Total Void Count | Sum of transactions flagged in `pos_voids_raw` or `receipt_voids`. |
| Register Session | Shift drawer lifecycle recorded in `register_sessions` and `register_reconciliations`. |

## Metrics

- **ZREL Net Sales** = SUM(`zrel_net_sales`) from daily flash summaries; Store s01 reports $1,342.92 against a network sum of $9,087.56 across 8 stores.
- **Store Flash Void Count** = COUNT(`void_count`) from `pos_voids_raw` / daily view; Store s01 reflects 0 voids for the reporting flash date.
- **Average Ticket (s01 POS)** = SUM(`gross_amount`) / COUNT(`ticket_id`) in `pos_s01_tickets`; lifetime baseline evaluates to $10.72 across 2,199 tickets ($23,576.02 gross).
- **Z-Report Tender Variance** = SUM(`tender_amount`) from `pos_s01_tenders` ($25,122.76 across 2,133 rows) minus ticket totals ($23,576.02).

## Status and Store Flash Encodings

| Stored value | Meaning | Counts toward net sales |
| --- | --- | --- |
| `ZREL` | Released net sales transaction status from reconciled POS sessions. | Yes |
| `store_id = 1` | Store s01: reported $1,342.92 ZREL net sales, 0 voids. | Yes |
| `store_id = 2` | Store s02: reported $1,707.57 ZREL net sales, 0 voids. | Yes |
| `store_id = 3` | Store s03: reported $965.74 ZREL net sales, 0 voids. | Yes |
| `store_id = 4` | Store s04: reported $876.53 ZREL net sales, 0 voids. | Yes |
| `store_id = 5` | Store s05: reported $1,136.66 ZREL net sales, 0 voids. | Yes |
| `store_id = 6` | Store s06: reported $1,173.29 ZREL net sales, 0 voids. | Yes |
| `store_id = 7` | Store s07: reported $825.50 ZREL net sales, 0 voids. | Yes |
| `store_id = 8` | Store s08: reported $1,059.35 ZREL net sales, 0 voids. | Yes |

## Reporting Caveats

- Flash views `view_daily_sales_flash_summary_YYYY_MM_DD` report 8 rows daily (stores 1–8); all 8 stores reported `void_count = 0` for this flash snapshot.
- Store s01 has 51 records in `pos_s01_z_reports` spanning 2026-08-01 to 2026-08-17; flash reports must reconcile against closed register batches only.
- Raw ticket items in `pos_s01_ticket_items` total 5,382 rows ($24,271.05 gross) and do not reflect item-level promo adjustments until final Z-clearing.