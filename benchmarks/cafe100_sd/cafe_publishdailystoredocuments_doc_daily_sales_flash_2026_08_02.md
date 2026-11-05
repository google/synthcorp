# Daily Sales Flash — 2026-08-02 (15:30:00)

Published `2026-08-02 15:30:00` for `business_date = '2026-08-02'`. Covers 2 registers across the `2026-08-01` to `2026-08-02` operational window (464 total `receipts` rows, $5,792.08 gross; 11 total `receipt_voids` rows; 0 `refunds` rows).

## 1. Terminology

| Term | Definition |
| --- | --- |
| `business_date` | Accounting date (`2026-08-02`) assigned to `receipts`, `register_sessions`, and `register_reconciliations`. |
| `zrel_net_sales` | Pre-tax revenue from released (`ZREL`) receipts; $2,666.98 on `2026-08-02` across 213 receipts. |
| `void_count` | Voided tickets on `business_date`, matching both `zvoid_receipt_count` (4) and `receipt_voids` rows (4) for `2026-08-02`. |
| `over_short` | Drawer cash variance per session in `register_reconciliations` (`cash_counted` minus `cash_expected`). |

## 2. Metrics & Formulas

- **ZREL Total Amount** = `zrel_net_sales` ($2,666.98) + `zrel_tax_amount` ($226.73) = `zrel_total_amount` ($2,893.71) across `zrel_receipt_count` = 213 receipts on `2026-08-02`.
- **Cash Variance (`over_short`)** = `cash_counted` − `cash_expected` per `register_id` and `business_date` in `register_reconciliations`.
- **Daily Void Count (`void_count`)** = COUNT of `receipts` with status `'ZVOID'` (`zvoid_receipt_count` = 4 on `2026-08-02`), which equals rows in `receipt_voids` for that `business_date` (`v_void_count_view_2026_08_02`).

## 3. Status Encodings

| Stored value | Meaning | Counts toward `zrel_net_sales` |
| --- | --- | --- |
| `ZREL` | Released, settled receipt (213 receipts on `2026-08-02`). | Yes |
| `ZVOID` | Voided receipt; logged in `receipt_voids` (4 on `2026-08-02`; 11 across `2026-08-01`..`2026-08-02`). | No |

## 4. Register Reconciliation (`2026-08-02`)

| `register_id` | `opened_by_employee_id` | `opened_at` | `closed_at` | `cash_expected` | `cash_counted` | `over_short` |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 6 | `2026-08-02 05:30:00` | `2026-08-02 14:00:00` | $306.34 | $305.34 | -$1.00 |
| 2 | 13 | `2026-08-02 05:30:00` | `2026-08-02 14:00:00` | $98.18 | $95.18 | -$3.00 |

## 5. Reporting Caveats

- `daily_sales_summary`, `register_sessions`, `cash_drawer_counts`, and `register_reconciliations` each contain 4 rows spanning `2026-08-01` to `2026-08-02` (2 registers × 2 days); always filter by `business_date = '2026-08-02'`.
- Unfiltered `receipts` (464 rows, $5,792.08) and `receipt_payments` (436 rows, $6,153.29) include `2026-08-01` activity and non-`ZREL` rows.
- `refunds` has 0 rows; all reversals are tracked via `ZVOID` and `receipt_voids` (11 total rows, 4 on `2026-08-02`).