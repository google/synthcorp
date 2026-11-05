# Daily Sales Flash — 2026-08-08 (15:30:00)

Published at `2026-08-08 15:30:00` (`daily sales flash`) for `business_date = '2026-08-08'`. Across the operational window `2026-08-01` to `2026-08-08`, `receipts` holds 1,842 rows ($23,201.13 gross, $12.60 average), `receipt_voids` holds 34 rows, and `register_reconciliations` holds 16 rows across 2 `registers`.

## 1. Terminology

| Term | Definition |
| --- | --- |
| `business_date` | Operating date (`2026-08-08`) tying `receipts`, `register_sessions`, and `register_reconciliations`. |
| `zrel_net_sales` | Released pre-tax sales for the business date ($3,168.54 on `2026-08-08`). |
| `zrel_total_amount` | Released gross receipts including `zrel_tax_amount` ($269.39 tax; $3,437.93 total on `2026-08-08`). |
| `void_count` | Count of `receipt_voids` rows matching `zvoid_receipt_count` (5 on `2026-08-08`; tracked in `view_zvoid_count_2026_08_08`). |
| `over_short` | Register cash variance between counted and expected drawer cash. |

## 2. Metrics & Formulas

- **ZREL Total Amount** = `zrel_net_sales` + `zrel_tax_amount` ($3,168.54 + $269.39 = $3,437.93 across `zrel_receipt_count = 231` on `2026-08-08`).
- **Cash Over/Short** = `cash_counted` − `cash_expected` in `register_reconciliations` (net `0.00` across both registers on `2026-08-08`).
- **Void Parity** = `zvoid_receipt_count` in `receipts` must equal `void_count` in `receipt_voids` (5 = 5 on `2026-08-08`).

## 3. Status Encodings

| Stored value | Meaning | Counts toward net sales |
| --- | --- | --- |
| `ZREL` | Released, settled POS receipt (231 receipts on `2026-08-08`). | Yes |
| `ZVOID` | Voided POS receipt paired with a `receipt_voids` record (5 on `2026-08-08`; 34 cumulative). | No |

## 4. Register Reconciliation (`2026-08-08`)

| `register_id` | `opened_by_employee_id` | `opened_at` | `closed_at` | `cash_expected` | `cash_counted` | `over_short` |
| --- | --- | --- | --- | --- | --- | --- |
| `1` | `13` | `2026-08-08 05:30:00` | `2026-08-08 14:00:00` | 237.65 | 236.65 | -1.0 |
| `2` | `6` | `2026-08-08 05:30:00` | `2026-08-08 14:00:00` | 274.76 | 275.76 | 1.0 |

## 5. Reporting Caveats

- Both register sessions close at `14:00:00` before the `15:30:00` flash cutoff (`register_sessions`, `cash_drawer_counts`, and `register_reconciliations` each have 16 rows over `2026-08-01`..`2026-08-08`).
- `daily_sales_summary` contains 16 rows (`2026-08-01`..`2026-08-08`, 2 per day by register); sum across both registers to match store-level `zrel_net_sales`.
- `receipt_payments` totals $24,744.07 across 1,753 rows, exceeding `receipts` ($23,201.13 across 1,842 rows); do not derive `zrel_net_sales` from `receipt_payments`.
- Daily void audit views switched naming from `v_void_count_view_YYYY_MM_DD` (`2026-08-01`..`2026-08-07`) to `view_zvoid_count_2026_08_08` on `2026-08-08`.