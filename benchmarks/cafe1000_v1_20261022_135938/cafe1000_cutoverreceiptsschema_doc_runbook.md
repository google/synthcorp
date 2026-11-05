# Receipts Cutover & Reconciliation Runbook

## Terminology

| Term | Definition |
| --- | --- |
| Day 20 Pre-Opening | Database state frozen at 2026-08-20 05:00:00 prior to store trading. |
| Cutover Snapshot | Point-in-time table `__snapshot_receipts_v1` preserving 14,533 baseline rows. |
| Legacy Receipts | Transactions from 2026-08-01 to 2026-08-19 containing `NULL` `brand_code`. |
| Branded Receipts | Transactions captured post-cutover mapped to the 2 registered entities in `brands`. |

## Metrics & Thresholds

- **Gross Revenue Reconciliation** = SUM(`total_amount`) from `receipts`; cutover baseline must match $156,276.24 across 14,533 rows (average ticket $10.75).
- **Line Item Revenue Variance** = SUM(`line_total`) from `receipt_lines` ($160,935.00 across 35,651 rows) − SUM(`total_amount`) from `receipts` ($156,276.24).
- **Payment Coverage Ratio** = SUM(`payment_amount`) from `receipt_payments` ($166,061.00 across 14,024 rows) ÷ SUM(`total_amount`) from `receipts`; baseline is 1.0626.
- **Legacy Null Rate** = COUNT(CASE WHEN `brand_code` IS NULL THEN 1 END) ÷ COUNT(`receipt_id`); pre-opening threshold is 1.00 (14,533 records).

## Brand Code Encodings

| Stored value | Meaning | Included in brand reports |
| --- | --- | --- |
| `NULL` | Unassigned legacy receipt prior to 2026-08-20 05:00:00 snapshot. | Yes (via default fallback) |
| Assigned ID 1 | Primary retail coffee concept brand. | Yes |
| Assigned ID 2 | Secondary retail concept brand. | Yes |

## Reporting Caveats

- All 14,533 rows in `receipts` between 2026-08-01 and 2026-08-19 store `NULL` for `brand_code` and require COALESCE to avoid dropping sales.
- Table snapshot `__snapshot_receipt_lines_v1` contains 11,646 rows ($50,217.25), whereas full active `receipt_lines` contains 35,651 rows ($160,935.00).
- Offline table backup `receipts_bak_20260815` contains 14,533 rows matching the active operational gross total of $156,276.24.
- POS sync covers 18 registers across 26 stores; unpartitioned queries during ALTER TABLE execution must reference snapshot tables.