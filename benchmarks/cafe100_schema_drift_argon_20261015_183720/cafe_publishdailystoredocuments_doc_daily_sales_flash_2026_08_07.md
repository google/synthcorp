# Daily Sales Flash — 2026-08-07 (15:30:00)

Published at `2026-08-07 15:30:00` for `business_date = '2026-08-07'`. Covers 2 registers across the 2026-08-01 to 2026-08-07 window (1,596 `receipts` total, $19,975.39 gross, 29 `receipt_voids`, 14 `register_reconciliations`).

## 1. Terminology

| Term | Definition |
| --- | --- |
| `business_date` | Operating date (`2026-08-07`) bound to `register_sessions` (`05:30:00` to `14:00:00`). |
| `zrel_net_sales` | Pre-tax revenue from `ZREL` receipts ($2,945.46 on 2026-08-07). |
| `void_count` | Count of `ZVOID` receipts matching `receipt_voids` rows for the day (5 on 2026-08-07; 29 across 2026-08-01..2026-08-07). |
| `over_short` | Drawer variance in `register_reconciliations`: `cash_counted - cash_expected`. |

## 2. Metrics & Formulas

- **ZREL Total Amount** = `zrel_net_sales` ($2,945.46) + `zrel_tax_amount` ($250.44) = `zrel_total_amount` ($3,195.90) across `zrel_receipt_count` = 227 receipts.
- **Over / Short (`over_short`)** = `cash_counted` − `cash_expected` per `register_id` in `register_reconciliations`. Net store cash variance on `2026-08-07` is +$1.00 ($1.50 on Register 2 + -$0.50 on Register 1).
- **Void Parity** = `zvoid_receipt_count` (5) must equal `void_count` (5) logged in `receipt_voids` and `v_void_count_view_2026_08_07`.

## 3. Status Encodings

| Stored value | Meaning | Counts toward net sales |
| --- | --- | --- |
| `ZREL` | Released, settled POS receipt (227 on `2026-08-07`). | Yes |
| `ZVOID` | Voided receipt backed by a `receipt_voids` record (5 on `2026-08-07`). | No |

## 4. Register Reconciliation (`2026-08-07`)

| `register_id` | `opened_by_employee_id` | `opened_at` | `closed_at` | `cash_expected` | `cash_counted` | `over_short` |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 13 | 2026-08-07 05:30:00 | 2026-08-07 14:00:00 | $177.54 | $177.04 | -$0.50 |
| 2 | 6 | 2026-08-07 05:30:00 | 2026-08-07 14:00:00 | $341.51 | $343.01 | $1.50 |

## 5. Reporting Caveats

- `daily_sales_summary` and `register_reconciliations` have 14 rows (2 per day across `registers` 1 and 2 for `2026-08-01`..`2026-08-07`); sum both registers to match the daily flash totals.
- `receipt_payments` (1,522 rows, $21,306.14 gross) includes gift card loads and tips (`tip_pools` = $2,750.13 across 7 rows) and will not equal `receipts` ($19,975.39).
- `refunds` (1 row, $3.00) are tracked in a separate table and do not convert a `ZREL` receipt into `ZVOID`.