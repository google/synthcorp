# Shift Handover Note — 2026-08-11 15:30:00

Operational summary for business date `2026-08-11` across 2 active registers (22 cumulative sessions in `register_sessions`, `cash_drawer_counts`, and `register_reconciliations` from `2026-08-01` to `2026-08-11`). Cumulative store volume stands at 2,520 `receipts` ($31,656.99 gross, $12.56 average) and 47 `receipt_voids`.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | Single till window (`05:30:00` to `14:00:00`) logged in `register_sessions` per `register_id`. |
| Expected Cash | System-calculated drawer baseline stored in `cash_expected` prior to physical count. |
| ZREL Receipt | Finalized, revenue-generating POS ticket contributing to `zrel_net_sales` and `zrel_total_amount`. |
| ZVOID Receipt | Cancelled POS ticket tracked in `zvoid_receipt_count` and logged in `receipt_voids`. |

## 2. Metrics & Formulas

- **Drawer Over/Short** = `cash_counted` − `cash_expected` (from `cash_drawer_counts` and `register_reconciliations`). On `2026-08-11`, both registers posted an `over_short` of `$1.50` ($3.00 combined overage).
- **Daily Gross ZREL Total** = `zrel_net_sales` + `zrel_tax_amount` = `zrel_total_amount`. For `2026-08-11`: `$2,818.38` + `$239.66` = `$3,058.04` across `219` `zrel_receipt_count`.
- **Receipt Line Gross** = SUM(`receipt_lines` revenue) + SUM(`receipt_line_modifiers` revenue). Cumulative store totals are `$21,658.20` across 4,984 lines plus `$2,558.25` across 4,792 modifiers.

## 3. Register & Receipt Encodings

| Stored Value | Meaning | Counts Toward Net Sales |
| --- | --- | --- |
| `register_id = 1` | Primary till (`opened_by_employee_id = 13`); `cash_expected` $244.04, `cash_counted` $245.54, `over_short` $1.50. | Yes |
| `register_id = 2` | Secondary till (`opened_by_employee_id = 6`); `cash_expected` $280.34, `cash_counted` $281.84, `over_short` $1.50. | Yes |
| `ZREL` | Released/completed receipt (`219` on `2026-08-11`; `$2,818.38` net, `$3,058.04` total). | Yes |
| `ZVOID` | Voided receipt (`4` in `zvoid_receipt_count` and `4` in `void_count` on `2026-08-11`). | No |

## 4. Reporting Caveats & Next-Day Opening Handover

- **Void alignment:** On `2026-08-11`, `zvoid_receipt_count` (4) equals `void_count` (4). Exclude all 47 cumulative `receipt_voids` and 2 `refunds` ($12.00 total) when calculating realized sales.
- **Payment vs. Receipt gross:** Cumulative `receipt_payments` (2,398 rows, `$33,725.33`) exceed `receipts` gross (`$31,656.99`) due to 213 `gift_card_transactions` (`$4,896.21`) and 11 `tip_pools` (`$4,221.47`).
- **Opening crew actions:** Shift templates start at `05:30` and `06:00`. Openers must verify the `$1.50` overage per drawer, keep `grinder_calibrations` within `26.0`–`30.0` (24 logged), and address the 3 `inspection_findings` recorded on `2026-08-11` following the `2026-08-10` health inspection.