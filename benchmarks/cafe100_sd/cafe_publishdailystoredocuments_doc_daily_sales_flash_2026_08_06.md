# Daily Sales Flash (`2026-08-06 15:30:00`)

Document type `daily sales flash` for `business_date` `2026-08-06`. Across the 2026-08-01 to 2026-08-06 operational window, `receipts` holds 1,358 rows ($16,970.66 gross, $12.50 average) and `receipt_voids` holds 24 rows.

## 1. Terminology

| Term | Definition |
| --- | --- |
| `business_date` | Store operating date (`2026-08-06` for this flash); spans session `opened_at` (`05:30:00`) to `closed_at` (`14:00:00`). |
| `zrel_net_sales` | Pre-tax revenue on released (`ZREL`) receipts; $2,583.62 on `2026-08-06`. |
| `void_count` | Count of `receipt_voids` rows matching `zvoid_receipt_count`; 7 on `2026-08-06` (24 total from 2026-08-01 to 2026-08-06). |
| `over_short` | Drawer variance per register session in `register_reconciliations` (12 rows across 2 `registers`). |

## 2. Metrics & Formulas

- **ZREL Total Amount** = `zrel_net_sales` + `zrel_tax_amount`. On `2026-08-06`: $2,583.62 + $219.73 = $2,803.35 across 202 `zrel_receipt_count`.
- **Register Over/Short** = `cash_counted` − `cash_expected` per `register_id` and `business_date`.
- **Daily Void Count** = `COUNT(*)` from `receipt_voids` (or `v_void_count_view_2026_08_06`), which equals `zvoid_receipt_count` (7 on `2026-08-06`).

## 3. Status Encodings

| Stored value | Meaning | Counts toward net sales |
| --- | --- | --- |
| `ZREL` | Released, finalized receipt (`zrel_receipt_count` = 202 on `2026-08-06`). | Yes (`zrel_net_sales` = $2,583.62) |
| `ZVOID` | Voided receipt (`zvoid_receipt_count` = 7 on `2026-08-06`; logged in `receipt_voids`). | No |

## 4. Register Reconciliation (`2026-08-06`)

| `register_id` | `opened_by_employee_id` | `opened_at` | `closed_at` | `cash_expected` | `cash_counted` | `over_short` |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 6 | `2026-08-06 05:30:00` | `2026-08-06 14:00:00` | $271.88 | $273.38 | $1.50 |
| 2 | 13 | `2026-08-06 05:30:00` | `2026-08-06 14:00:00` | $216.53 | $214.53 | -$2.00 |

## 5. Reporting Caveats

- `daily_sales_summary` contains 12 rows for the 6-day window (`2026-08-01` to `2026-08-06`), storing 1 row per `register_id` per `business_date`; sum across both registers to match store-level `zrel_net_sales` ($2,583.62).
- `receipt_payments` (1,296 rows, $18,110.24 gross) and `gift_card_transactions` (139 rows, $3,508.87 gross) include gift card reloads (`v_gc_reload_count_view_2026_08_06`) and will not equal `receipts` ($16,970.66).
- `refunds` (1 row, $3.00 across the 6-day window) are tracked separately from `receipt_voids` (24 rows) and do not increment `zvoid_receipt_count`.