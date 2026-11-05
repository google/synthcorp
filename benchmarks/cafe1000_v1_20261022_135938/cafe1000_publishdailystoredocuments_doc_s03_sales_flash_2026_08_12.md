# Store s03 Daily Sales Flash Reference

Operational flash metrics and reconciliation rules for store `s03` (`store_id = 3`) within the 8-store daily reporting network.

## 1. Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Net sales finalized at register Z-close, excluding tax, tips, and voids. |
| Total Void Count | Count of invalidated line items or canceled tickets prior to tender posting. |
| Daily Sales Flash | Fast-polling intraday summary table (`view_daily_sales_flash_summary_YYYY_MM_DD`). |
| Z-Report | Final register reconciliation extract stored in `pos_s03_z_reports` and `pos_z_reports`. |

## 2. Metric Formulas and Thresholds

- **ZREL Net Sales**: `SUM(pos_s03_tickets.total_amount - pos_s03_tickets.tax_amount)` filtered by status `'ZREL'`. Flash figure for store 3 is `$906.06`.
- **Total Void Count**: `COUNT(receipt_voids.receipt_id)` or `COUNT(pos_voids_raw.ticket_id)` per store; flash reports `0` across all 8 active stores.
- **Tender Variance**: `SUM(pos_s03_tenders.amount) - pos_s03_z_reports.gross_sales`; must equal `$0.00` during end-of-day register balancing.
- **Cash Discrepancy Flag**: `ABS(cash_drawer_counts.actual_amount - cash_drawer_counts.expected_amount) > 5.00` triggers manual audit.

## 3. Status Encodings

| Stored value | Meaning | Counts toward revenue |
| --- | --- | --- |
| `ZREL` | Finalized register release cleared for revenue posting. | Yes |
| `VOID` | Cancelled pre-settlement ticket (`receipt_voids`). | No |
| `REFUND` | Settled transaction reversed post-close (`refunds`). | No |

## 4. Reporting Caveats

- Store `s03` accounts for `$906.06` of the `$8,573.59` network flash total; all 8 reporting stores recorded `void_count = 0`.
- POS reconciliation across `pos_s03_tickets` shows 892 tickets ($9,141.26 gross), 2,135 items ($9,429.05 gross), and 22 Z-reports.
- Tender collections in `pos_s03_tenders` total 855 records ($9,678.25 gross) and exceed ZREL net sales due to tips and sales tax.
- In-flight register sessions or offline terminal syncs log to `pos_sync_errors` (5 network rows) and do not post to `view_daily_sales_flash_summary_*` until resolved.