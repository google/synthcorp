# Daily Sales Flash — 2026-08-01 (15:30:00)

Published at `2026-08-01 15:30:00` (`daily sales flash`) for `business_date` `2026-08-01`. Summarizes 237 total `receipts` ($3,090.70 unfiltered gross), 493 `receipt_lines`, 223 `receipt_payments` ($3,259.58), and 2 closed `register_sessions`.

## 1. Terminology

| Term | Definition |
| --- | --- |
| `business_date` | Operating date (`2026-08-01`) across `receipts`, `daily_sales_summary`, and `register_reconciliations`. |
| `zrel_net_sales` | Recognised net revenue from `ZREL` receipts ($3,004.18), excluding $255.40 in `zrel_tax_amount`. |
| `zrel_total_amount` | Recognised gross receipts (`zrel_net_sales` + `zrel_tax_amount` = $3,259.58), matching `receipt_payments` gross amount. |
| `void_count` | Count of `receipt_voids` rows (7), matching `zvoid_receipt_count` (7) and `v_void_count_view_2026_08_01` (1 row). |
| `over_short` | Drawer variance (`cash_counted` − `cash_expected`) in `register_reconciliations`. |

## 2. Metrics & Formulas

- **ZREL Net Sales** = $3,004.18 across `zrel_receipt_count` = 224 receipts (`zrel_tax_amount` = $255.40; `zrel_total_amount` = $3,259.58).
- **Void Count** = COUNT(`receipt_voids`) = 7 rows (`zvoid_receipt_count` = 7; `refunds` = 0 rows).
- **Cash Variance (`over_short`)** = `cash_counted` − `cash_expected` per `register_id`. Total `cash_expected` = $531.11; total `cash_counted` = $532.11; net `over_short` = +$1.00 across 2 `registers`.

## 3. Receipt Status Encodings

| Stored value | Meaning | Counts toward `zrel_net_sales` |
| --- | --- | --- |
| `ZREL` | Released, settled POS receipt (224 rows; $3,004.18 net, $3,259.58 total). | Yes |
| `ZVOID` | Voided receipt logged in `receipt_voids` (7 rows). | No |
| Other / Unsettled | Remaining 6 rows in `receipts` (237 total − 224 `ZREL` − 7 `ZVOID`). | No |

## 4. Register Reconciliation (`2026-08-01`)

| `register_id` | `opened_by_employee_id` | `opened_at` | `closed_at` | `cash_expected` | `cash_counted` | `over_short` |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 6 | `2026-08-01 05:30:00` | `2026-08-01 14:00:00` | $427.76 | $428.26 | $0.50 |
| 2 | 13 | `2026-08-01 05:30:00` | `2026-08-01 14:00:00` | $103.35 | $103.85 | $0.50 |

## 5. Reporting Caveats

- Unfiltered `receipts` (237 rows, $3,090.70 gross, $13.04 average) includes 7 `ZVOID` and 6 non-`ZREL` rows; always filter to the 224 `ZREL` rows for flash sales.
- `receipt_payments` has 223 rows totaling $3,259.58 (`zrel_total_amount`), because 1 of the 224 `ZREL` receipts was settled via full reward/promotion redemption (3 `reward_redemptions`, 75 `promotion_redemptions`) without a payment row.
- `daily_sales_summary` holds 2 rows for `2026-08-01` (one per `register_id`); sum both rows to reproduce store-level totals.
- Line-level gross amounts (`receipt_lines` $2,150.00 across 493 rows; `receipt_line_modifiers` $233.20 across 384 rows) exclude gift card loads (`gift_card_transactions`: 71 rows, $2,275.86) and tax.