# Shift Handover Note — 2026-08-14 15:30:00

Business date `2026-08-14` across 2 active registers (28 cumulative `register_sessions` and `register_reconciliations` from `2026-08-01` to `2026-08-14`; 3,165 total `receipts` totaling $39,625.19).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | One row in `register_sessions` paired 1:1 with `cash_drawer_counts` and `register_reconciliations`. |
| Over/Short | Drawer variance (`over_short`) between `cash_counted` and `cash_expected` at session close. |
| ZREL Receipt | Completed POS ticket included in daily `zrel_net_sales` ($2,482.46 on `2026-08-14`). |
| ZVOID Receipt | Cancelled POS ticket logged in `receipt_voids` (60 cumulative rows; 4 on `2026-08-14`). |

## 2. Reconciliations & Metrics (`2026-08-14`)

- **Drawer Variance (`over_short`)** = `cash_counted` − `cash_expected`. Combined variance on `2026-08-14` is -$2.50 (`cash_counted` $496.78 vs. `cash_expected` $499.28).
- **Daily Gross Receipts (`zrel_total_amount`)** = `zrel_net_sales` ($2,482.46) + `zrel_tax_amount` ($211.07) = $2,693.53 across `zrel_receipt_count` = 196.
- **Grinder Calibration Window** = `grinder_calibrations` must remain within 26.0 to 30.0 (30 total calibrations logged).

| `register_id` | `opened_by_employee_id` | `opened_at` | `closed_at` | `cash_expected` | `cash_counted` | `over_short` |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 13 | 2026-08-14 05:30:00 | 2026-08-14 14:00:00 | $161.49 | $160.99 | -$0.50 |
| 2 | 6 | 2026-08-14 05:30:00 | 2026-08-14 14:00:00 | $337.79 | $335.79 | -$2.00 |

## 3. Transaction Encodings

| Stored Code | Meaning | Counts Toward Sales |
| --- | --- | --- |
| `ZREL` | Released/settled receipt (`zrel_receipt_count` = 196 on `2026-08-14`). | Yes |
| `ZVOID` | Voided receipt (`zvoid_receipt_count` = 4, `void_count` = 4 on `2026-08-14`). | No |

## 4. Opening Crew Handover & Caveats

- **Shift Templates:** Opening shifts start at `05:30` or `06:00` (`shift_templates`). Verify both drawers start at baseline before `05:30:00` punches.
- **View Naming Cutover:** Daily audit views changed schema on `2026-08-08` from `v_void_count_view_YYYY_MM_DD` (`2026-08-01`..`2026-08-07`) to `view_zvoid_count_YYYY_MM_DD` (`2026-08-08`..`2026-08-14`).
- **Payment vs. Receipt Totals:** Cumulative `receipt_payments` ($42,242.94 across 3,007 rows) exceed `receipts` ($39,625.19 across 3,165 rows) because gift card reloads (`gift_card_transactions`, 254 rows, $5,701.55) and tip allocations ($5,263.27 across 55 rows) settle through payments.
- **Pending Close Items:** 3 open `maintenance_work_orders` and 3 `inspection_findings` (from `2026-08-11`) remain active for morning crew follow-up; `payroll_runs` has 0 rows for the `2026-08-14` pay period.