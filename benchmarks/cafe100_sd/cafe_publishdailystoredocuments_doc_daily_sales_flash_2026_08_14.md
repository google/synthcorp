# Daily Sales Flash — 2026-08-14 (Published 15:30:00)

Store-level operational flash for `business_date = '2026-08-14'`. Cumulative period `2026-08-01` to `2026-08-14`: 3,165 `receipts` ($39,625.19 gross), 60 `receipt_voids`, 28 `register_sessions`, and 28 `register_reconciliations` across 2 `registers`.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Business Date | `business_date` on `receipts`, `daily_sales_summary`, `register_sessions`, and `register_reconciliations`. |
| ZREL | Released, finalized POS receipt (`zrel_receipt_count`, `zrel_net_sales`, `zrel_tax_amount`, `zrel_total_amount`). |
| ZVOID / Void Count | Voided receipt excluded from net sales (`zvoid_receipt_count` / `void_count`); logged in `receipt_voids`. |
| Over / Short | Cash drawer variance (`over_short`) per register reconciliation at shift close. |

## 2. Metrics & Formulas

- **ZREL Total Amount** = `zrel_net_sales` + `zrel_tax_amount`. On `2026-08-14`: `2482.46 + 211.07 = 2693.53` across `196` `zrel_receipt_count`.
- **Void Count** = `COUNT(*)` of `receipt_voids` (matching `zvoid_receipt_count`). On `2026-08-14`: `4` (`zvoid_receipt_count = 4`, `void_count = 4`, verifiable via `view_zvoid_count_2026_08_14`).
- **Over / Short** = `cash_counted` − `cash_expected` in `register_reconciliations`. On `2026-08-14`, combined cash expected was `499.28` vs. counted `496.78` (net `over_short = -2.50`).

## 3. Status Encodings

| Stored value | Meaning | Counts toward net sales |
| --- | --- | --- |
| `ZREL` | Released, completed receipt (`196` on `2026-08-14`; `$2,482.46` net, `$2,693.53` total). | Yes |
| `ZVOID` | Voided receipt (`4` on `2026-08-14`; `60` cumulative in `receipt_voids`). | No |

## 4. Register Reconciliations (2026-08-14)

| `register_id` | `opened_by_employee_id` | `opened_at` | `closed_at` | `cash_expected` | `cash_counted` | `over_short` |
| --- | --- | --- | --- | --- | --- | --- |
| `1` | `13` | `2026-08-14 05:30:00` | `2026-08-14 14:00:00` | `161.49` | `160.99` | `-0.5` |
| `2` | `6` | `2026-08-14 05:30:00` | `2026-08-14 14:00:00` | `337.79` | `335.79` | `-2.0` |

## 5. Reporting Caveats

- `daily_sales_summary` contains 28 rows for the 14-day window (`2026-08-01` to `2026-08-14`, 2 registers per day); always sum across `register_id` or filter appropriately for store-level totals.
- `receipts` gross sum ($39,625.19 across 3,165 rows) and `receipt_payments` ($42,242.94 across 3,007 rows) differ from `zrel_net_sales` due to tax, tips (`tip_pools` = $5,263.26), gift card loads, and 60 `receipt_voids`.
- Customer `refunds` (3 rows, $16.00 cumulative) are tracked in `refunds`, separate from `ZVOID` (`receipt_voids`).
- Daily verification views change naming convention on `2026-08-08` from `v_void_count_view_YYYY_MM_DD` (`2026-08-01`..`07`) to `view_zvoid_count_YYYY_MM_DD` (`2026-08-08`..`14`).