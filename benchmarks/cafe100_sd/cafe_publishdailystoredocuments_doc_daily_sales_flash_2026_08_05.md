# Daily Sales Flash — 2026-08-05

Published `2026-08-05 15:30:00` for `business_date = '2026-08-05'`. Across the 2026-08-01 to 2026-08-05 operational window, the database holds 1,145 `receipts` ($14,277.74 gross revenue, $12.47 average ticket), 17 `receipt_voids`, 10 `register_sessions`, and 10 `register_reconciliations` across 2 `registers`.

## 1. Terminology

| Term | Definition |
| --- | --- |
| `business_date` | Accounting date (`2026-08-05`) tying `receipts`, `register_sessions`, and `register_reconciliations`. |
| `zrel_net_sales` | Pre-tax sales from released (`ZREL`) receipts; $2,617.99 on `2026-08-05`. |
| `zrel_total_amount` | Gross settled receipt total (`zrel_net_sales` + `zrel_tax_amount`); $2,840.64 on `2026-08-05`. |
| `void_count` | Voided receipt count tracked in `receipt_voids` and `v_void_count_view_2026_08_05`; 1 on `2026-08-05`. |
| `over_short` | Drawer variance (`cash_counted` − `cash_expected`) in `register_reconciliations`. |

## 2. Metric Formulas & 2026-08-05 Flash Figures

- **`zrel_receipt_count`** = `COUNT(*)` from `receipts` WHERE `status = 'ZREL'` AND `business_date = '2026-08-05'` → **205**.
- **`zrel_net_sales`** = `SUM(net_sales)` from `receipts` WHERE `status = 'ZREL'` → **$2,617.99**.
- **`zrel_tax_amount`** = `SUM(tax_amount)` from `receipts` WHERE `status = 'ZREL'` → **$222.65**.
- **`zrel_total_amount`** = `zrel_net_sales` + `zrel_tax_amount` (`2617.99 + 222.65`) → **$2,840.64**.
- **`zvoid_receipt_count` / `void_count`** = `COUNT(*)` of `ZVOID` receipts in `receipts` matched to `receipt_voids` → **1** (out of 17 total `receipt_voids` across 2026-08-01..2026-08-05).
- **`over_short`** = `cash_counted` − `cash_expected` per `register_id` in `register_reconciliations`.

## 3. Receipt Status Encodings

| Stored value | Meaning | Counts toward `zrel_net_sales` |
| --- | --- | --- |
| `ZREL` | Released, settled POS receipt (205 on `2026-08-05`). | Yes |
| `ZVOID` | Voided receipt logged in `receipt_voids` (1 on `2026-08-05`). | No |

## 4. Register Reconciliation (`2026-08-05`)

| `register_id` | `opened_by_employee_id` | `opened_at` | `closed_at` | `cash_expected` | `cash_counted` | `over_short` |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 6 | `2026-08-05 05:30:00` | `2026-08-05 14:00:00` | $175.72 | $176.72 | $1.00 |
| 2 | 13 | `2026-08-05 05:30:00` | `2026-08-05 14:00:00` | $195.56 | $196.56 | $1.00 |

## 5. Reporting Caveats

- Both registers closed at `2026-08-05 14:00:00`, 90 minutes prior to the `15:30:00` flash publication.
- `daily_sales_summary`, `register_sessions`, `cash_drawer_counts`, and `register_reconciliations` store 10 rows each (2 registers × 5 days, `2026-08-01` to `2026-08-05`); always filter by `business_date` and `register_id` to prevent cross-register duplication.
- `refunds` (1 row, $3.00 across 2026-08-01..2026-08-05) are tracked separately from `receipt_voids` (17 rows) and are excluded from `void_count`.