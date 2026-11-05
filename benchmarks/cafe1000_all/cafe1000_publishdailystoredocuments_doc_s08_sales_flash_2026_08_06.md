# Store s08 Daily Sales Flash & Reconciliations Reference

Operational window: 2026-08-01 to 2026-08-06. Covers daily sales flash reporting across stores 1 through 8, focusing on Store 8 (`pos_s08_tickets`, 436 rows; `pos_s08_z_reports`, 10 rows).

## 1. Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Net sales finalized and reported via register Z-reports (`pos_z_reports.gross_sales` minus discounts/returns). |
| Total Void Count | Count of voided line items or transactions recorded in `pos_voids_raw` and `receipt_voids`. |
| Flash Summary | Daily snapshot materialized in `view_daily_sales_flash_summary_YYYY_MM_DD` across active stores. |
| Register Reconciliation | End-of-day register balancing entry stored in `register_reconciliations` (108 rows). |

## 2. Bespoke Metric Formulas & Thresholds

- **ZREL Net Sales**: Sum of net sales from Z-reports across closed registers for the operating day. For Store 8, flash value is $655.06 (overall 8-store flash total: $6,679.77).
- **Void Count**: `COUNT(*)` from `pos_voids_raw` or `receipt_voids` linked to the daily shift; threshold is 0 for standard flash sign-off.
- **Store 8 Average Ticket**: `SUM(pos_s08_tickets.total)` ÷ `COUNT(pos_s08_tickets.id)` = $3,936.38 ÷ 436 = $9.03.
- **Store 8 Tender Reconciliation Variance**: Difference between `pos_s08_tenders` ($4,152.56 across 419 records) and `pos_s08_tickets` ($3,936.38).

## 3. Daily Flash Store Breakdown

| Store ID | Stored ZREL Net Sales | Stored Void Count | Counts in Flash Aggregate |
| --- | --- | --- | --- |
| 1 | $1,327.84 | 0 | Yes |
| 2 | $1,048.90 | 0 | Yes |
| 3 | $663.27 | 0 | Yes |
| 4 | $860.96 | 0 | Yes |
| 5 | $796.30 | 0 | Yes |
| 6 | $582.89 | 0 | Yes |
| 7 | $744.50 | 0 | Yes |
| 8 | $655.06 | 0 | Yes |

## 4. Reporting Caveats

- `pos_z_reports` cover up to 2026-08-05 across 85 rows; intraday figures for 2026-08-06 remain unreconciled until end-of-day batch processing.
- Store 8 ticket items (`pos_s08_ticket_items`, 949 rows, $4,069.00) reflect pre-discount item totals; do not use item sums directly for ZREL net revenue without joining discounts.
- Void counts in daily flash views default to 0 when filtered for finalized completed register sessions.
- 2 sync errors exist in `pos_sync_errors`; check against register sessions before finalizing monthly reconciliations.