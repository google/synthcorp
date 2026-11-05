# Daily Sales Flash — 2026-08-09

Published at 2026-08-09 15:30:00 for `business_date = '2026-08-09'`. Store-wide operational history spans 2026-08-01 to 2026-08-09 across 2,056 `receipts` ($25,914.38 gross, $12.60 average), 18 `register_sessions`, and 18 `register_reconciliations`.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Business Date | `business_date` (`2026-08-09`); accounting date for POS sessions and sales summaries. |
| Register Session | One row in `register_sessions` bounded by `opened_at` and `closed_at`, initiated by `opened_by_employee_id`. |
| Void Count | `void_count` / `zvoid_receipt_count`; receipts voided on the business date and logged in `receipt_voids` (38 rows total across 2026-08-01..2026-08-09). |
| Cash Over/Short | Variance between physical drawer count (`cash_counted`) and system expectation (`cash_expected`) in `register_reconciliations`. |

## 2. Metrics & Formulas

- **ZREL Net Sales** (`zrel_net_sales`) = $2,646.85 across `zrel_receipt_count` = 202 receipts for `business_date = '2026-08-09'`.
- **ZREL Total Amount** (`zrel_total_amount`) = `zrel_net_sales` ($2,646.85) + `zrel_tax_amount` ($225.01) = $2,871.86.
- **Daily Void Count** = 4 (`zvoid_receipt_count` = 4, `void_count` = 4), cross-referenced in `view_zvoid_count_2026_08_09`.
- **Cash Over/Short** (`over_short`) = `cash_counted` − `cash_expected`. Combined 2026-08-09 net variance across both registers is +$1.50 ($380.76 counted vs. $379.26 expected).

## 3. Status Encodings

| Stored Value | Meaning | Counts Toward Sales |
| --- | --- | --- |
| `ZREL` | Released, finalized POS receipt (202 receipts on 2026-08-09). | Yes |
| `ZVOID` | Voided POS receipt; mirrored in `receipt_voids` (4 receipts on 2026-08-09; 38 cumulative). | No |

## 4. Register Reconciliation (2026-08-09)

| `register_id` | `opened_by_employee_id` | `opened_at` | `closed_at` | `cash_expected` | `cash_counted` | `over_short` |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 13 | 2026-08-09 05:30:00 | 2026-08-09 14:00:00 | $176.09 | $175.59 | -$0.50 |
| 2 | 6 | 2026-08-09 05:30:00 | 2026-08-09 14:00:00 | $203.17 | $205.17 | +$2.00 |

## 5. Reporting Caveats

- Both registers (`registers` = 2 rows) closed at `2026-08-09 14:00:00`, 90 minutes prior to the `15:30:00` flash publication.
- Daily void audit views changed naming convention on 2026-08-08 from `v_void_count_view_YYYY_MM_DD` (2026-08-01..2026-08-07) to `view_zvoid_count_YYYY_MM_DD` (2026-08-08..2026-08-09).
- Refunds (`refunds` = 2 rows, $12.00 total across 2026-08-01..2026-08-09) are tracked separately from `receipt_voids` (38 rows).
- `daily_sales_summary` (18 rows across 9 days) stores 2 rows per `business_date` (one per `register_id`); sum both rows to match store-level `zrel_net_sales`.