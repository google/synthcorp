# Daily Sales Flash — 2026-08-13 (15:30:00)

Published `2026-08-13 15:30:00` for `business_date = '2026-08-13'`. Summarizes daily receipt metrics and register cash reconciliations across 2 active registers (13-day cumulative store volume: 2,959 `receipts`, $37,102.78 gross; 56 `receipt_voids`; 26 `register_reconciliations`).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Business Date | Accounting date (`business_date`) assigned to `register_sessions`, `receipts`, and `register_reconciliations`. |
| ZREL | Released, settled POS receipts included in daily net and gross sales. |
| ZVOID | Cancelled POS receipts recorded in `receipts` and linked to `receipt_voids`. |
| Over / Short | Cash drawer variance (`over_short`) at register close (`14:00:00`). |

## 2. Metrics & Formulas

- **ZREL Net Sales** = `zrel_net_sales` (`$2,568.45` on `2026-08-13`), calculated as `zrel_total_amount` (`$2,786.84`) − `zrel_tax_amount` (`$218.39`).
- **ZREL Receipt Count** = `zrel_receipt_count` (`190` receipts on `2026-08-13`).
- **Void Count** = `void_count` (`4` rows in `receipt_voids` on `2026-08-13`), matching `zvoid_receipt_count` (`4`) and audited via `view_zvoid_count_2026_08_13`.
- **Cash Over/Short** = `cash_counted` − `cash_expected` in `register_reconciliations`. Combined `2026-08-13` net variance across both registers is `-$1.00` (`$383.98` counted vs. `$384.98` expected).

## 3. Receipt Status Encodings

| Stored value | Meaning | Counts toward net sales |
| --- | --- | --- |
| `ZREL` | Released, settled customer receipt (`190` on `2026-08-13`). | Yes |
| `ZVOID` | Voided receipt (`4` on `2026-08-13`; `56` total in `receipt_voids`). | No |

## 4. Register Reconciliation (`2026-08-13`)

| `register_id` | `opened_by_employee_id` | `opened_at` | `closed_at` | `cash_expected` | `cash_counted` | `over_short` |
| --- | --- | --- | --- | --- | --- | --- |
| `1` | `6` | `2026-08-13 05:30:00` | `2026-08-13 14:00:00` | `$222.65` | `$219.65` | `-$3.00` |
| `2` | `13` | `2026-08-13 05:30:00` | `2026-08-13 14:00:00` | `$162.33` | `$164.33` | `+$2.00` |

## 5. Reporting Caveats

- `daily_sales_summary`, `register_sessions`, and `register_reconciliations` store one row per register per day (26 rows each across `2026-08-01` to `2026-08-13`); sum across `register_id` for store-level totals.
- Void auditing views changed naming convention on `2026-08-08`: use `v_void_count_view_YYYY_MM_DD` for `2026-08-01`..`2026-08-07` and `view_zvoid_count_YYYY_MM_DD` for `2026-08-08`..`2026-08-13`.
- Refunds (`3` rows, `$16.00` total in `refunds`) are tracked separately from `ZVOID` receipts and do not increment `void_count`.