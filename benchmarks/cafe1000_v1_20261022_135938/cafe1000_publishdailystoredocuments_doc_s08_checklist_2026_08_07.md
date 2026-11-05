# Store s08 Operational Opening and Closing Checklist

## Terminology

| Term | Definition |
| --- | --- |
| Z-Report | Terminal register settlement report closing daily sessions; stored in `pos_s08_z_reports`. |
| Drawer Count | Physical currency tally recorded in `cash_drawer_counts` during opening and register closure. |
| Grinder Calibration | Morning espresso calibration logging particle size/flow from 18.0 to 38.0 in `grinder_calibrations`. |
| Sanitation Check | Food-contact surface cleaning logged per shift in `sanitation_checks` (112 enterprise rows). |

## Metrics and Thresholds

- **Ticket Gross Variance** = SUM(`pos_s08_tenders.amount`) − SUM(`pos_s08_tickets.total`); across 2026-08-01 to 2026-08-06, tenders sum to $4,863.35 over 497 records against $4,602.94 over 517 tickets.
- **Grinder Calibration Limits** = Target range strictly bounded between 18.0 and 38.0 in `grinder_calibrations.setting`.
- **Average Item Yield** = COUNT(`pos_s08_ticket_items.id`) / COUNT(`pos_s08_tickets.id`), running at 2.15 items per ticket (1,109 items across 517 tickets).
- **Opening Shift Threshold** = Earliest morning shift begins at 05:30 (`shift_templates.start_time`); latest closing start template is 13:00.

## Register and Audit Encodings

| Stored Value | Meaning | Counts Toward Settlement |
| --- | --- | --- |
| `pos_s08_z_reports` | Verified daily register closeout (12 rows, 2026-08-01 to 2026-08-06). | Yes |
| `cash_drawer_counts` | Physical cash audit per register session (126 enterprise rows). | Yes |
| `temperature_readings` | Refrigeration and milk food-safety validation (448 enterprise rows). | No |
| `sanitation_checks` | Shift cleaning routines completed (112 enterprise rows). | No |

## Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 rows; compliance audits must join `sanitation_checks`, `grinder_calibrations`, and `pos_s08_z_reports` directly.
- `pos_s08_z_reports` has 12 records spanning 2026-08-01 to 2026-08-06; day 2026-08-07 closing is unfinalized as of simulation timestamp 2026-08-07 15:30:00.
- `view_food_safety_log_summary_2026_08_07` reports 0 rows due to mid-afternoon run time, whereas 2026-08-01 through 2026-08-06 contain 1 to 3 daily logs.
- Store s08 ticket tenders (497 rows, $4,863.35) diverge from total receipts (517 tickets) due to open mid-shift transactions on 2026-08-07.