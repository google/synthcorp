# Store s05 Opening and Closing Checklist Reference

## Terminology

| Term | Definition |
| --- | --- |
| Z-Report | Terminal end-of-day register settlement report stored in `pos_s05_z_reports`. |
| Cash Drawer Count | Physical currency tally stored in `cash_drawer_counts` verified at shift close. |
| Sanitation Check | Area cleanliness and safety log stored in `sanitation_checks`. |
| Grinder Calibration | Opening espresso dial-in calibration logged in `grinder_calibrations`. |

## Operational Thresholds and Formulas

- **Grinder Dial-In Target**: `grinder_calibrations.calibration_value` must fall within the range `18.0` to `35.0` during the morning opening routine.
- **Drawer Settlement Variance**: `cash_drawer_counts.amount` − `register_reconciliations.expected_amount`; threshold is `$0.00` variance before drawer closure.
- **Ticket Settlement Total**: SUM(`pos_s05_tickets.total_amount`) across `pos_s05_tickets`; Store s05 totals `$1,532.39` across 172 records (average ticket `$8.91`).
- **Tender Balancing**: SUM(`pos_s05_tenders.amount`) matches settled POS payments; Store s05 totals `$1,587.40` across 161 transactions (average `$9.86`).

## Operational Task Categories

| Routine | Source Table | Scope | Mandatory Timing |
| --- | --- | --- | --- |
| Equipment Dial-In | `grinder_calibrations` | 48 total rows | Shift start (earliest template `05:30`) |
| Temperature Audit | `temperature_readings` | 192 total rows | Opening and closing checks |
| Sanitation Routine | `sanitation_checks` | 48 total rows | Opening, operational, and closing |
| Daily Settlement | `pos_s05_z_reports` | 4 store rows | Store close |

## Reporting Caveats

- `store_tasks` and `store_task_completions` contain `0` rows; operational checklist compliance must be queried directly from `sanitation_checks`, `grinder_calibrations`, and `register_reconciliations`.
- `pos_s05_z_reports` spans 4 rows covering `2026-08-01` to `2026-08-02`; `2026-08-03` closing reconciliation resides in active `register_sessions` and `cash_drawer_counts`.
- Line item revenue from `pos_s05_ticket_items` totals `$1,581.00` across 372 rows (average `$4.25`) and does not equal tender totals due to modifiers and transaction adjustments.