# Daily Sales Flash (`daily sales flash`) — 2026-08-03 15:30:00

Published at `2026-08-03 15:30:00` for `business_date` `2026-08-03`. System-wide (`2026-08-01` to `2026-08-03`), `receipts` holds 693 rows ($8,675.24 gross) and `receipt_voids` holds 13 rows.

## 1. Terminology

| Term | Definition |
| --- | --- |
| `business_date` | Operating date (`2026-08-03`); groups `receipts`, `register_sessions`, and `register_reconciliations`. |
| `zrel_net_sales` | Pre-tax sales from `ZREL` receipts (`$2,874.66` on `2026-08-03`). |
| `void_count` | Count of `ZVOID` receipts matching `receipt_voids` entries for the day (`2` on `2026-08-03`). |
| `over_short` | Drawer cash variance per register session (`cash_counted` minus `cash_expected`). |

## 2. Metrics & Formulas

- **ZREL Total Amount** = `zrel_net_sales` (`$2,874.66`) + `zrel_tax_amount` (`$244.51`) = `zrel_total_amount` (`$3,119.17`) across `zrel_receipt_count` (`221` receipts) on `2026-08-03`.
- **Void Count** = `zvoid_receipt_count` (`2`) from `receipts` WHERE status is `ZVOID`, matching `void_count` (`2`) in `receipt_voids` (and `v_void_count_view_2026_08_03`).
- **Register Over/Short** = `cash_counted` − `cash_expected` in `register_reconciliations`.

## 3. Receipt Status Encodings

| Stored value | Meaning | Counts toward net sales |
| --- | --- | --- |
| `ZREL` | Released, completed POS receipt (`221` on `2026-08-03`). | Yes |
| `ZVOID` | Voided POS receipt (`2` on `2026-08-03`; logged in `receipt_voids`). | No |

## 4. Register Reconciliation (`2026-08-03`)

| `register_id` | `opened_by_employee_id` | `opened_at` | `closed_at` | `cash_expected` | `cash_counted` | `over_short` |
| --- | --- | --- | --- | --- | --- | --- |
| `1` | `6` | `2026-08-03 05:30:00` | `2026-08-03 14:00:00` | `$292.53` | `$293.03` | `$0.50` |
| `2` | `13` | `2026-08-03 05:30:00` | `2026-08-03 14:00:00` | `$250.05` | `$252.05` | `$2.00` |

## 5. Reporting Caveats

- `daily_sales_summary` contains 6 rows across `2026-08-01`..`2026-08-03` (1 row per `register_id` per `business_date`); sum across both registers to match flash totals.
- `refunds` has 0 rows; all reversals are recorded as `ZVOID` in `receipts` and `receipt_voids` (13 total rows across the 3-day window).
- `receipt_payments` (655 rows, `$9,272.46`) exceeds `receipts` gross (`$8,675.24`) due to tips (`tip_pools`: `$1,184.13`) and gift card activity (`gift_card_transactions`: 98 rows, `$2,794.06`). Do not compute `zrel_net_sales` from `receipt_payments`.