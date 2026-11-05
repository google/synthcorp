# Store s03 Daily Sales Flash Reference

Operational guide for daily revenue flash reporting across company stores, focusing on Store s03 (`store_id = 3`) net sales and POS reconciliation figures.

## 1. Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Net sales recognized from completed register transactions matching POS Z-report totals. |
| Void Count | Count of line-item or transaction voids recorded during register sessions. |
| Daily Sales Flash | Daily summary row in `view_daily_sales_flash_summary_YYYY_MM_DD` reporting 8 active stores. |
| Z-Report | Final end-of-day register reconciliation record (`pos_z_reports`, `pos_s03_z_reports`). |

## 2. Bespoke Metric Formulas & Targets

- **Store s03 Flash Net Sales** = SUM(`zrel_net_sales`) for `store_id = 3`; benchmark is exactly $893.78 across 8 store flash reporting.
- **Store Flash Net Sales Benchmark** = System flash slice totals: Store 1 ($1673.49), Store 2 ($1556.20), Store 3 ($893.78), Store 4 ($900.88), Store 5 ($863.72), Store 6 ($1089.51), Store 7 ($464.78), Store 8 ($1159.27). Total = $8,601.63.
- **Void Count Threshold** = SUM(`void_count`) = 0 for daily flash qualification across all 8 store flash records.
- **Store s03 Ticket Sales** = SUM(`gross_amount`) across 1134 rows in `pos_s03_tickets`, totaling $11,838.23 (avg $10.44/ticket).

## 3. Status Encodings

| Stored value | Meaning | Counts toward revenue |
| --- | --- | --- |
| `ZREL` | Released Z-report reconciled sales transaction | Yes |
| `0` | Zero void status count per flash reporting line | N/A |

## 4. Reporting Caveats

- `pos_s03_z_reports` contains 28 records covering 2026-08-01 through 2026-08-14; reconcile daily against `register_reconciliations` (270 rows systemwide).
- Flash view `view_daily_sales_flash_summary_*` generates exactly 8 rows per execution date (`store_id` 1 to 8).
- Store s03 tenders (`pos_s03_tenders`, 1089 rows, $12,581.20) exceed ticket total ($11,838.23) due to modifier receipts and tender fees.
- Item level line sales for Store s03 derive from `pos_s03_ticket_items` (2739 rows, $12,205.55 gross amount).