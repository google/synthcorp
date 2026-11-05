# Daily Sales Flash (`2026-08-04` @ `15:30:00`)

Document type `daily sales flash` covering `business_date = '2026-08-04'` across 2 registers (out of 935 total `receipts` and 8 `register_reconciliations` from `2026-08-01` to `2026-08-04`).

## 1. Terminology

| Term | Definition |
| --- | --- |
| `business_date` | Accounting date (`2026-08-04`) bounding `receipts`, `register_sessions`, and `register_reconciliations`. |
| `zrel_net_sales` | Net sales excluding tax from settled (`ZREL`) receipts; `$2,943.51` on `2026-08-04`. |
| `void_count` | Count of voided transactions matching `zvoid_receipt_count` and `receipt_voids` rows (`3` on `2026-08-04`; `16` total across the 4-day window). |
| `over_short` | Drawer variance between physical count and expected cash per session. |

## 2. Metrics & Formulas

- **ZREL Total Amount** = `zrel_net_sales` (`$2,943.51`) + `zrel_tax_amount` (`$250.28`) = `zrel_total_amount` (`$3,193.79`) across `zrel_receipt_count` (`231` receipts).
- **Cash Over/Short** = `cash_counted` − `cash_expected` per `register_id` in `register_reconciliations` (net `+$1.00` across both registers on `2026-08-04`).
- **Void Count** = COUNT of `receipts` with status `'ZVOID'` (`zvoid_receipt_count = 3`), equal to rows in `receipt_voids` (`void_count = 3`) for the date.

## 3. Receipt Status Encodings

| Stored value | Meaning | Counts toward net sales |
| --- | --- | --- |
| `ZREL` | Released / settled receipt (`231` on `2026-08-04`). | Yes |
| `ZVOID` | Voided receipt (`3` on `2026-08-04`, logged in `receipt_voids`). | No |

## 4. Register Reconciliation (`2026-08-04`)

| `register_id` | `opened_by_employee_id` | `opened_at` | `closed_at` | `cash_expected` | `cash_counted` | `over_short` |
| --- | --- | --- | --- | --- | --- | --- |
| `1` | `13` | `2026-08-04 05:30:00` | `2026-08-04 14:00:00` | `$278.79` | `$280.29` | `+$1.50` |
| `2` | `6` | `2026-08-04 05:30:00` | `2026-08-04 14:00:00` | `$203.16` | `$202.66` | `-$0.50` |

## 5. Reporting Caveats

- Both register sessions close at `14:00:00` (`closed_at = '2026-08-04 14:00:00'`) before the `15:30:00` flash publication.
- `receipts` (935 four-day rows, `$11,652.75` gross) includes `ZVOID` rows; always filter to `'ZREL'` or query `daily_sales_summary` (8 rows) to match `zrel_net_sales`.
- `refunds` (1 row, `$3.00` total across `2026-08-01`..`2026-08-04`) is stored separately from `receipt_voids` (16 rows) and excluded from `void_count`.
- Date-scoped view `v_void_count_view_2026_08_04` (1 row) pre-aggregates the `2026-08-04` void count (`3`).