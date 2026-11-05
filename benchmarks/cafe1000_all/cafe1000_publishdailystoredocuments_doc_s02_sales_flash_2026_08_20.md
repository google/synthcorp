# Store s02 Daily Sales Flash Reference

## Terminology

| Term | Definition |
| --- | --- |
| Daily Sales Flash | Immediate intraday readout of store revenue compiled from POS terminal reports prior to GL posting. |
| ZREL Net Sales | Register net sales derived from terminal Z-report records (`pos_z_reports`, `pos_s02_z_reports`). |
| Void Count | Total count of voided receipts or ticket cancellations logged during the shift (`receipt_voids`, `pos_voids_raw`). |
| Register Reconciliation | Verification log balancing terminal tenders against drawer counts (`register_reconciliations`, `cash_drawer_counts`). |

## Metric Formulas & Thresholds

- **ZREL Net Sales** = SUM(`pos_z_reports.gross_sales`) − SUM(`pos_discounts_raw.amount`) − SUM(`pos_voids_raw.amount`); Store s02 flash value is 1897.86 (Store 1: 2150.81, Store 3: 1160.67, Store 4: 1182.83, Store 5: 1299.07, Store 6: 929.11, Store 7: 1175.75, Store 8: 1316.82).
- **Flash Void Count** = COUNT(`pos_voids_raw.void_id`) or COUNT(`receipt_voids.receipt_id`); evaluates to 0 across all 8 reporting stores in this flash snapshot.
- **Drawer Discrepancy** = `cash_drawer_counts.actual_amount` − `register_reconciliations.expected_amount`; threshold is $0.00 variance before shift sign-off.

## Status Encodings

| Stored value | Meaning | Counts toward net sales |
| --- | --- | --- |
| `ZREL` | Register release status indicating finalized end-of-day register closure. | Yes |
| `VOID` | Voided transaction or line cancellation recorded in `receipt_voids` (302 system rows). | No |
| `COMP` | Complimentary shift item or concession logged under promotional adjustments. | No |

## Reporting Caveats

- Flash figures reflect terminal register metrics; Store s02 has 2,403 tickets, 2,316 tenders, and 57 Z-reports in local staging (`pos_s02_tickets`, `pos_s02_z_reports`).
- Flash reporting excludes off-premise digital dispatch channels (`online_orders` has 4,383 rows; `dd_orders` has 1,152 rows).
- A flash `void_count` of 0 indicates zero voided transactions in the active flash slice, not the entire database lifespan.
- Final accounting reconciliation requires all 360 `register_sessions` and `register_reconciliations` to match before GL export.