# Daily Sales Flash — 2026-08-12 (15:30:00)

Published `2026-08-12 15:30:00` for `business_date = '2026-08-12'`. Window `2026-08-01` to `2026-08-12`: 2,752 `receipts` ($34,494.43 gross, $12.53 avg), 52 `receipt_voids`, 24 `register_sessions`, and 24 `register_reconciliations` across 2 `registers`.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Flash Net Sales | Recognized pre-tax revenue (`zrel_net_sales`) from `ZREL` receipts for a `business_date`. |
| Void Count | Cancelled transactions (`void_count` / `zvoid_receipt_count`) recorded in `receipts` and `receipt_voids`. |
| Cash Over/Short | Drawer variance (`over_short`) per closed `register_sessions` row in `register_reconciliations`. |

## 2. Metrics & Formulas (2026-08-12)

- **ZREL Net Sales (`zrel_net_sales`)** = `zrel_total_amount` − `zrel_tax_amount` for `ZREL` receipts. On `2026-08-12`: $3,037.24 − $237.93 = $2,799.31 across `zrel_receipt_count` = 223.
- **Void Count (`void_count`)** = COUNT of `ZVOID` rows in `receipts` (`zvoid_receipt_count` = 5) matching `receipt_voids` (`void_count` = 5, indexed in `view_zvoid_count_2026_08_12`).
- **Cash Variance (`over_short`)** = `cash_counted` − `cash_expected` in `register_reconciliations`. On `2026-08-12`, total expected = $350.18, total counted = $345.68, net `over_short` = -$4.50.

## 3. Receipt Status Encodings

| Stored value | Meaning | Counts toward net sales |
| --- | --- | --- |
| `ZREL` | Released, settled POS receipt (223 on `2026-08-12`; $2,799.31 net, $237.93 tax, $3,037.24 total). | Yes |
| `ZVOID` | Voided receipt logged in `receipt_voids` (5 on `2026-08-12`; 52 total from `2026-08-01` to `2026-08-12`). | No |

## 4. Register Reconciliation (`2026-08-12`)

| `register_id` | `opened_by_employee_id` | `opened_at` | `closed_at` | `cash_expected` | `cash_counted` | `over_short` |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 13 | 2026-08-12 05:30:00 | 2026-08-12 14:00:00 | 153.64 | 150.64 | -3.0 |
| 2 | 6 | 2026-08-12 05:30:00 | 2026-08-12 14:00:00 | 196.54 | 195.04 | -1.5 |

## 5. Reporting Caveats

- `daily_sales_summary` (24 rows across 12 days) partitions by `register_id` (2 rows per `business_date`); sum across registers to match the store-level flash (`zrel_net_sales` = $2,799.31).
- Daily audit views changed naming conventions on `2026-08-08`: query `v_void_count_view_YYYY_MM_DD` for `2026-08-01`..`2026-08-07` and `view_zvoid_count_YYYY_MM_DD` for `2026-08-08`..`2026-08-12`.
- `refunds` (2 rows, $12.00 gross) are tracked separately from `receipt_voids` (52 rows) and do not increment `zvoid_receipt_count`.