# Cash Handling, Void Protocol, and Register Reconciliation Policy

## 1. Terminology

| Term | Definition |
| --- | --- |
| Settled Receipt | A row in `receipts` where `status_code = 'ZREL'` and `payment_method` is populated. |
| Counter Cancellation | An order cancelled at the counter before tendering payment, marked `status_code = 'ZVOID'` with `payment_method` as `NULL`. |
| Daily Closing | The 2:00 PM procedure reconciling each of the 2 rows in `registers` (`register_id` 1 and 2) separately in `register_reconciliations`. |
| Physical Count | The actual physical drawer cash counted at 2:00 PM, recorded in `register_reconciliations.cash_counted`. |

## 2. Metrics & Formulas

- **Recognized Revenue (`total_sales`)** = `SUM(total_amount)` from `receipts` WHERE `status_code = 'ZREL'`. Excludes `status_code = 'ZVOID'`.
- **Expected Cash (`cash_expected`)** = `SUM(total_amount)` from `receipts` for a given `register_id` and `business_date` WHERE `status_code = 'ZREL'` AND `payment_method = 'Cash'`.
- **Drawer Variance (`over_short`)** = `ROUND(cash_counted - cash_expected, 2)` in `register_reconciliations`, evaluated per `register_id` (1 and 2) at the 2:00 PM closing.

## 3. Status & Payment Encodings

| Column | Stored Value | Meaning | Counts Toward Revenue & Cash |
| --- | --- | --- | --- |
| `status_code` | `'ZREL'` | Settled receipt; payment tendered. | Yes |
| `status_code` | `'ZVOID'` | Guest cancelled at counter before payment. | No |
| `payment_method` | `'Cash'` | Physical cash tendered at register. | Yes (included in `cash_expected`) |
| `payment_method` | `NULL` | Unpaid counter cancellation (`'ZVOID'`). | No |

## 4. Reporting Caveats

- **Audit Trail Preservation:** Receipts with `status_code = 'ZVOID'` retain all rung-up rows in `receipt_lines` and keep non-zero `subtotal`, `tax_amount`, and `total_amount` in `receipts`. Queries summing `receipts` or `receipt_lines` without filtering `status_code = 'ZREL'` will overstate `total_sales` and item volumes.
- **Register Separation:** `register_reconciliations` logs `register_id` 1 and `register_id` 2 as distinct rows per `business_date` at 2:00 PM; never aggregate drawer counts across registers prior to computing `over_short`.
- **Cash Filtering:** Only receipts with both `status_code = 'ZREL'` and `payment_method = 'Cash'` contribute to `cash_expected`.
- **Baseline State:** At `2026-08-01 04:30:00`, `registers` has 2 rows and `menu_items` has 16 rows ($74.50 gross amount, $4.66 average), while `receipts`, `receipt_lines`, `register_reconciliations`, and `daily_sales_summary` contain 0 rows.