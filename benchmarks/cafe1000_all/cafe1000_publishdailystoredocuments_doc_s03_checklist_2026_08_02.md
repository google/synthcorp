# Store s03 Opening and Closing Checklist Reference

Operational checklist rules, register settlements, and sanitation verification for store s03 as of 2026-08-02 15:30:00.

## Terminology

| Term | Definition |
| --- | --- |
| Opening Checklist | Morning verification including grinder calibration (18.0–35.0 setting) and refrigeration temperature checks. |
| Closing Checklist | Evening verification covering `pos_s03_z_reports`, cash drawer reconciliation, and sanitation checks. |
| Z-Report | Final register settlement report generated at terminal close; captures daily gross sales and tender sums. |
| Cash Drawer Count | Physical count entry in `cash_drawer_counts` verified against `register_reconciliations`. |

## Metrics & Thresholds

- **Register Settlement Variance** = `cash_drawer_counts.counted_amount` − `register_reconciliations.expected_amount`. Must equal $0.00 before session close.
- **Grinder Calibration Range**: `grinder_calibrations.setting` must register between 18.0 and 35.0; readings outside this range block espresso bar opening.
- **Store s03 POS Settlement Total** = SUM(`pos_s03_tenders.amount`) = $919.39 across 90 tender records (matching `pos_s03_tickets` gross revenue of $854.34 across 92 tickets).
- **Sanitation Completion Rate** = Count of `sanitation_checks` marked passing ÷ scheduled checks. Network stores logged 32 sanitation checks between 2026-08-01 and 2026-08-02.

## Checklist Task & Record Encodings

| Stored value | Meaning | Counts toward completion |
| --- | --- | --- |
| `pos_s03_z_reports` | End-of-day register settlement (2 rows generated for 2026-08-01). | Yes |
| `temperature_readings` | Refrigeration unit check (128 system rows logged across stores). | Yes |
| `grinder_calibrations` | Grind size dial-in verification (32 system rows logged). | Yes |
| `sanitation_checks` | Deep-clean and contact surface sanitation log (32 system rows). | Yes |

## Reporting Caveats

- `store_task_templates` contains 12 definitions, but `store_tasks` and `store_task_completions` currently contain 0 rows; checklist audit queries must join directly against `sanitation_checks`, `temperature_readings`, and `pos_s03_z_reports`.
- Store s03 recorded 92 tickets and 210 ticket items ($876.75 gross items), but only 2 `pos_s03_z_reports` for 2026-08-01.
- All store hours and operational shifts operate under timezone `America/Los_Angeles`.
- Register session counts (`register_sessions`) across all 18 network registers total 36 rows for the 2026-08-01 to 2026-08-02 window.