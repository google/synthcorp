# Daily Sales Flash — 2026-08-11 (15:30:00)

Published at `2026-08-11 15:30:00` for `business_date = '2026-08-11'`. Database scope (`2026-08-01` to `2026-08-11`): 2,520 `receipts` ($31,656.99 gross, $12.56 avg), 47 `receipt_voids`, 22 `register_reconciliations`, and 22 `daily_sales_summary` rows.

## 1. Terminology

| Term | Definition |
| --- | --- |
| ZREL | Released/settled receipt (`status = 'ZREL'`) counted in sales. |
| ZVOID | Voided receipt (`status = 'ZVOID'`); paired with a `receipt_voids` row. |
| Void count | Daily count of `ZVOID` receipts (`zvoid_receipt_count` / `void_count`); equals 4 on `2026-08-11` (tracked in `view_zvoid_count_2026_08_11`). |
| Register reconciliation | End-of-session cash audit in `register_reconciliations` matching `cash_drawer_counts` to `register_sessions`. |

## 2. Metrics & Daily Figures (2026-08-11)

- **ZREL receipt count (`zrel_receipt_count`)** = `COUNT(*)` from `receipts` where `status = 'ZREL'` and `business_date = '2026-08-11'`: **219**.
- **ZREL net sales (`zrel_net_sales`)** = `SUM(net_amount)` for `ZREL` receipts: **$2,818.38**.
- **ZREL tax amount (`zrel_tax_amount`)** = `SUM(tax_amount)` for `ZREL` receipts: **$239.66**.
- **ZREL total amount (`zrel_total_amount`)** = `zrel_net_sales + zrel_tax_amount`: **$3,058.04**.
- **Void count (`zvoid_receipt_count` / `void_count`)** = `COUNT(*)` of `ZVOID` receipts / `receipt_voids` on `2026-08-11`: **4** (out of 47 cumulative `receipt_voids`).
- **Over/short (`over_short`)** = `cash_counted - cash_expected` in `register_reconciliations`: **+$1.50** per register (**+$3.00** storewide).

## 3. Receipt Status Encodings

| Stored value | Meaning | Counts toward net sales |
| --- | --- | --- |
| `ZREL` | Settled retail receipt (219 on `2026-08-11`). | Yes |
| `ZVOID` | Voided receipt recorded in `receipt_voids` (4 on `2026-08-11`; 47 total). | No |

## 4. Register Reconciliation (2026-08-11)

| `register_id` | `opened_by_employee_id` | `opened_at` | `closed_at` | `cash_expected` | `cash_counted` | `over_short` |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 13 | `2026-08-11 05:30:00` | `2026-08-11 14:00:00` | $244.04 | $245.54 | $1.50 |
| 2 | 6 | `2026-08-11 05:30:00` | `2026-08-11 14:00:00` | $280.34 | $281.84 | $1.50 |

## 5. Reporting Caveats

- `daily_sales_summary` contains 22 rows across the 11-day window (`2026-08-01` to `2026-08-11`), so storewide daily queries must aggregate across rows or filter by `business_date`.
- Daily void audit views changed naming convention on `2026-08-08` from `v_void_count_view_YYYY_MM_DD` (`2026-08-01`..`07`) to `view_zvoid_count_YYYY_MM_DD` (`2026-08-08`..`11`).
- Both registers closed at `14:00:00` prior to the `15:30:00` flash publication.