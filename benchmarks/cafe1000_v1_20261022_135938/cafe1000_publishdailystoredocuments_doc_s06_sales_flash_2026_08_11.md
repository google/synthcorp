# Store s06 Daily Sales Flash Reference

Operational snapshot as of 2026-08-11 15:30:00 for Store 6 (`s06`) and network daily flash summary.

## 1. Business Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Net revenue recognized upon register Z-close after net discount adjustments, excluding voids. |
| Sales Flash | Daily preliminary store revenue extract derived across operational units 1 through 8. |
| Void Count | Total count of voided receipts or lines logged in POS prior to transaction completion. |
| Z-Report | POS end-of-day register balancing audit row stored in `pos_s06_z_reports`. |

## 2. Metric Formulas & Thresholds

- **ZREL Net Sales** = `SUM(zrel_net_sales)` aggregated by `store_id` in `view_daily_sales_flash_summary_*`; Store 6 posts $1,068.03.
- **Void Count** = `COUNT(void_count)` from `pos_voids_raw` or `receipt_voids`; flash records `0` across stores 1–8.
- **Store 6 Cumulative Ticket Revenue** = `SUM(total_amount)` from `pos_s06_tickets`; totals $8,076.33 across 812 tickets.
- **Tender Reconciliation Variance** = `SUM(pos_s06_tenders.amount)` ($8,571.20 across 786 rows) − `SUM(pos_s06_tickets.total_amount)` ($8,076.33); flagged when variance ≠ $0.00.

## 3. Status Encodings

| Stored value | Meaning | Counts toward flash |
| --- | --- | --- |
| `ZREL` | Reconciled register sales released to reporting. | Yes |
| `VOID` | Cancelled line or ticket recorded in `pos_voids_raw` (146 rows) or `receipt_voids` (166 rows). | No |

## 4. Reporting Caveats

- Daily flash table snapshot reflects Store 6 ZREL net sales of $1,068.03 and 0 voids; network peer net sales range from $858.73 (Store 4) to $1,485.68 (Store 1).
- `pos_s06_z_reports` contains 20 reports spanning window 2026-08-01 through 2026-08-10.
- POS line items (`pos_s06_ticket_items`: 1,886 rows, $8,337.80) exceed ticket totals ($8,076.33) due to pre-tender modifier and discount adjustments.
- All 8 store summary views (`view_daily_sales_flash_summary_2026_08_01` through `2026_08_11`) hold exactly 8 rows per business day.