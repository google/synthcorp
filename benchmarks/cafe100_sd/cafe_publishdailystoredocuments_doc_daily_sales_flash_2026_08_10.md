# Daily Sales Flash — 2026-08-10 (Published 15:30:00)

Operational Window: `2026-08-01` to `2026-08-10` (2,288 `receipts`, $28,790.46 gross revenue; 43 `receipt_voids`; 20 `register_sessions`; 20 `register_reconciliations`).

## 1. Terminology

| Term | Definition |
| --- | --- |
| `business_date` | Accounting date (`2026-08-10`) grouping register sessions (`05:30:00` to `14:00:00`) and daily summaries. |
| `zrel_net_sales` | Pre-tax revenue from released receipts (`ZREL`). On `2026-08-10`: $2,812.23. |
| `zrel_total_amount` | Gross receipts (`zrel_net_sales` + `zrel_tax_amount`). On `2026-08-10`: $3,051.36 ($2,812.23 net + $239.13 tax). |
| `void_count` | Cancelled receipts (`ZVOID`) logged in `receipt_voids`. On `2026-08-10`: 5. |
| `over_short` | Drawer variance in `register_reconciliations` comparing physical count to expected cash. |

## 2. Metrics & Formulas

- **ZREL Net Sales** = `zrel_total_amount` − `zrel_tax_amount` for `ZREL` receipts (`3051.36 - 239.13 = 2812.23` across 222 `zrel_receipt_count` on `2026-08-10`).
- **Drawer Over/Short** = `cash_counted` − `cash_expected` per `register_id` in `register_reconciliations`.
- **Store Net Cash Variance (`2026-08-10`)** = SUM(`over_short`) across `registers` (2 rows) = `0.50 + (-1.50) = -1.00` ($498.52 total `cash_counted` vs. $499.52 total `cash_expected`).

## 3. Status Encodings

| Stored value | Meaning | Counts toward net sales |
| --- | --- | --- |
| `ZREL` | Released, settled receipt (`zrel_receipt_count` = 222 on `2026-08-10`). | Yes |
| `ZVOID` | Voided receipt (`zvoid_receipt_count` = 5 on `2026-08-10`; 43 total in `receipt_voids`). | No |

## 4. Register Reconciliation (`2026-08-10`)

| `register_id` | `opened_by_employee_id` | `opened_at` | `closed_at` | `cash_expected` | `cash_counted` | `over_short` |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 13 | 2026-08-10 05:30:00 | 2026-08-10 14:00:00 | 355.04 | 355.54 | 0.5 |
| 2 | 6 | 2026-08-10 05:30:00 | 2026-08-10 14:00:00 | 144.48 | 142.98 | -1.5 |

## 5. Reporting Caveats

- `daily_sales_summary` (20 rows across 10 days) stores one row per `register_id` per `business_date`; sum across both registers to match store-level flash totals.
- Daily audit view naming changed on `2026-08-08`: `2026-08-01`..`2026-08-07` use `v_void_count_view_YYYY_MM_DD`, whereas `2026-08-08`..`2026-08-10` use `view_zvoid_count_YYYY_MM_DD`.
- `refunds` (2 rows, $12.00 total across `2026-08-01`..`2026-08-10`) are tracked separately from `receipt_voids` (43 rows) and do not increment `zvoid_receipt_count`.