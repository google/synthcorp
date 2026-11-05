# Store s08 Opening and Closing Checklist Operational Reference

Operational logging across 18 register sessions, 16 sanitation checks, and 64 temperature readings for 2026-08-01 under timezone America/Los_Angeles.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Opening Task | Mandatory preparation routine initiated under shift templates starting at `05:30`. |
| Settlement Reconciliation | End-of-day verification balancing `cash_drawer_counts` and card processing logs. |
| Grinder Calibration | Espresso extraction timing logged in `grinder_calibrations` between 20.0 and 35.0 seconds. |
| Food Safety Log | Daily log verified via `sanitation_checks` and `view_food_safety_log_summary_2026_08_01`. |

## 2. Bespoke Metrics & Thresholds

- **Cash Drawer Variance** = `counted_amount` - `expected_amount` from `cash_drawer_counts`; threshold is exactly $0.00 across all 18 drawers.
- **Grinder Calibration Range** = `calibration_value` from `grinder_calibrations`; must remain between 20.0 and 35.0 seconds (16 records logged).
- **Card Settlement Capture** = SUM(`amount`) from `card_settlements` ($161.71 across 8 batches) vs `gross_amount` from `cardproc_batches` ($4,000.00 across 8 batches).
- **Shift Punctuality** = `punch_time` from `time_punches` vs `start_time` in `shift_assignments` (70 total assignments, 70 punches recorded).

## 3. Status Encodings

| Stored value | Meaning | Counts toward completion |
| --- | --- | --- |
| `COMPLETED` | Task or check verified and signed off by shift supervisor. | Yes |
| `PENDING` | Routine scheduled but awaiting close-of-day register lock. | No |
| `FLAGGED` | Temperature or calibration reading out of specification. | No |
| `RECONCILED` | Register drawer matches settlement without overage or shortage. | Yes |

## 4. Reporting Caveats

- Store partition tables `pos_s08_tickets` and `pos_s08_z_reports` contain 0 rows; POS reporting must pull directly from central `receipts` (793 rows) and `register_reconciliations` (18 rows).
- Dynamic tracking tables `store_tasks` and `store_task_completions` contain 0 rows; procedures derive strictly from 12 `store_task_templates`.
- Shift assignments span 9 `shift_templates` starting between 05:30 and 13:00 on 2026-08-01.
- All 16 `sanitation_checks` and 64 `temperature_readings` strictly cover operations up to simulation cutoff 2026-08-01 15:30:00.