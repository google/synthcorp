# Store s07 Opening and Closing Checklist Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| Z-Report | Terminal closing summary produced per session (`pos_s07_z_reports`, 50 rows, 2026-08-01 to 2026-08-25). |
| Cash Drawer Count | Physical tender verification logged in `cash_drawer_counts` (468 rows network-wide) at open and close. |
| Register Reconciliation | Balancing comparison between tendered payments and POS session totals (`register_reconciliations`). |
| Sanitation Check | Food safety and area cleaning routine logged in `sanitation_checks` (416 rows, 2026-08-01 to 2026-08-26). |

## 2. Bespoke Metrics & Thresholds

- **Cash Variance** = `actual_amount` − `expected_amount` read from `int_cash_variances` (network gross -$38.00 across 324 records; average -$0.12).
- **Grinder Calibration Setting** = `setting_value` from `grinder_calibrations` (valid operational dial-in range: 15.0 to 38.0).
- **Register Settlement Net** = SUM(`pos_s07_tenders.amount`) ($25,605.84 across 2,026 rows) − SUM(`pos_s07_tickets.amount`) ($24,084.80 across 2,102 rows).

## 3. Status Encodings

| Stored value | Meaning | Counts toward completion |
| --- | --- | --- |
| `RECONCILED` | Register drawer balanced and verified against POS totals. | Yes |
| `VARIANCE` | Cash or tender discrepancy flagged during drawer count. | Yes |
| `OPEN` | Active register session initiated during 05:30 opening shift. | No |
| `CLOSED` | Completed session with final settlement and checklist signed off. | Yes |

## 4. Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 rows; checklist verification must be derived from `pos_s07_z_reports` and `sanitation_checks`.
- Store s07 POS reporting window ends on 2026-08-25, whereas simulation database state extends to 2026-08-26 15:30:00.
- All opening shifts begin at 05:30 per `shift_templates` under local store timezone `America/Los_Angeles`.
- Sanitation compliance relies on `temperature_readings` (1,665 rows) and `sanitation_checks` (416 rows); `temperature_excursions` has 0 rows.