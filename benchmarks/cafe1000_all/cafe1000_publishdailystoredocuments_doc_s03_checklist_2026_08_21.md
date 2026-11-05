# Store s03 Opening and Closing Checklist Reference

Operational checklist rules covering morning openings, register settlements, and sanitation verification across the network and store `s03`.

## Terminology

| Term | Definition |
| --- | --- |
| Opening Dial-in | Calibrating espresso grinder burrs prior to opening; tracked in `grinder_calibrations` (range 15.0–38.0). |
| Z-Report | Final register settlement report produced at close; stored in `pos_z_reports` and store-specific `pos_s03_z_reports`. |
| Drawer Variance | Discrepancy between physical drawer count (`cash_drawer_counts`) and expected cash recorded in `register_reconciliations`. |
| Sanitation Check | Documented operational sanitization routine logged per store in `sanitation_checks`. |

## Metrics & Thresholds

- **Store s03 Register Variance** = `actual_cash` − `expected_cash` from `register_reconciliations` (linked via `cash_drawer_counts`). Network-wide variance is captured in `int_cash_variances` (total $-18.00 across 234 rows).
- **Store s03 Average Ticket Amount** = SUM(`pos_s03_tickets.total_amount`) ÷ COUNT(`pos_s03_tickets.ticket_id`). Baseline for s03 is $10.91 across 1,634 tickets ($17,823.30 gross).
- **Shift Comp Ratio** = SUM(`comp_amount`) ÷ SUM(`gross_sales`) from `rpt_shift_comp_ratio_daily` (112 records, $2,778.26 total).
- **Grinder Calibration Threshold** = Operational burr dial-in setting must remain between 15.0 and 38.0 based on 338 logs in `grinder_calibrations`.

## Status Codes and Verification Encodings

| Stored value | Meaning | Checklist Pass / Counts |
| --- | --- | --- |
| `pos_s03_z_reports` | Generated register close report (40 records for s03, 2026-08-01 to 2026-08-20). | Yes |
| `sanitation_checks` | Sanitation checklist completion routine (336 system rows, 2026-08-01 to 2026-08-21). | Yes |
| `cardproc_batches` | Verified batch settlement across terminals (168 rows, $185,357.20 gross). | Yes |
| `pos_sync_errors` | Unsettled or broken register sync events (10 rows recorded). | No |

## Reporting Caveats

- `store_tasks` and `store_task_completions` currently contain 0 rows; task auditing must reference `sanitation_checks` (336 rows) and `pos_s03_z_reports` (40 rows).
- Operational data window for `pos_s03_z_reports` spans 2026-08-01 through 2026-08-20; simulation cutoff is 2026-08-21 15:30:00.
- POS ticket items for s03 total 4,075 lines ($18,334.65 gross) against 1,573 tender events ($18,907.19 gross), requiring reconciliations against tender surplus.
- Food safety summaries in `view_food_safety_log_summary_2026_08_07` report 0 logs; do not flag s03 missing logs on that specific date.