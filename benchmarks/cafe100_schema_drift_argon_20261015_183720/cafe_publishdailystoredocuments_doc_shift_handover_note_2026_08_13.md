# Shift Handover Note — 2026-08-13 15:30:00

Business date `2026-08-13` (operational window `2026-08-01` to `2026-08-13`): 2 `registers`, 26 cumulative `register_sessions`, 2,959 cumulative `receipts` ($37,102.78 gross).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | One row in `register_sessions`; paired 1:1 with `cash_drawer_counts` and `register_reconciliations` (26 rows each across 13 days). |
| Expected Cash | System-calculated drawer balance stored in `cash_expected`. |
| Counted Cash | Physical drawer count at shift close stored in `cash_counted`. |
| Void Record | Post-tender cancellation logged in `receipt_voids` (56 cumulative rows; 4 on `2026-08-13`). |

## 2. Metrics & Formulas

- **Drawer Over/Short** = `cash_counted` − `cash_expected` stored as `over_short` in `register_reconciliations`. For `2026-08-13`, net store variance across both registers is `-$1.00` (`-$3.00` + `$2.00`).
- **ZREL Gross Receipts** = `zrel_net_sales` + `zrel_tax_amount` = `zrel_total_amount`. On `2026-08-13`: `$2,568.45` + `$218.39` = `$2,786.84` across `190` receipts (`zrel_receipt_count`).
- **Void Alignment** = `zvoid_receipt_count` in daily flow equals `void_count` (`4` on `2026-08-13`).

## 3. Status Encodings & Daily Register Summary

| Code / ID | Meaning | Counts toward net sales |
| --- | --- | --- |
| `ZREL` | Released, completed receipt (`190` on `2026-08-13`, `$2,568.45` net). | Yes |
| `ZVOID` | Voided receipt (`4` on `2026-08-13`; `56` cumulative in `receipt_voids`). | No |

| `register_id` | `opened_by_employee_id` | `opened_at` | `closed_at` | `cash_expected` | `cash_counted` | `over_short` |
| --- | --- | --- | --- | --- | --- | --- |
| `1` | `6` | `2026-08-13 05:30:00` | `2026-08-13 14:00:00` | `$222.65` | `$219.65` | `-$3.00` |
| `2` | `13` | `2026-08-13 05:30:00` | `2026-08-13 14:00:00` | `$162.33` | `$164.33` | `$2.00` |

## 4. Reporting Caveats & Next-Day Opening Handover

- Both registers closed at `14:00:00`; this note publishes at `15:30:00` with no afternoon register sessions opened.
- Opening crew shift templates start at `05:30` and `06:00`; verify both drawers reset before `05:30:00` login.
- `pay_periods` starts `2026-08-14` (`0` rows in `payroll_runs`, `payroll_lines`, `payroll_deductions` as of `2026-08-13`).
- `receipt_payments` totals `$39,549.41` across `2,811` rows, exceeding `receipts` (`$37,102.78` across `2,959` rows) due to gift card loads (`241` rows in `gift_card_transactions`, `$5,444.10`) and tips (`13` `tip_pools`, `$4,947.20`).