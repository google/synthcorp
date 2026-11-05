# Store s05 Opening and Closing Operational Checklist Reference

## Terminology

| Term | Definition |
| --- | --- |
| Z-Report | End-of-day POS terminal settlement stored in `pos_s05_z_reports` (12 rows, 2026-08-01 to 2026-08-06). |
| Grinder Calibration | Espresso calibration record logged in `grinder_calibrations` (112 network rows, dialed between 18.0 and 38.0). |
| Sanitation Check | Routine hygiene audit recorded in `sanitation_checks` (112 network rows, 2026-08-01 to 2026-08-07). |
| Register Session | POS drawer shift cycle tracked in `register_sessions` (126 network rows, paired with `cash_drawer_counts`). |

## Bespoke Metric Formulas and Thresholds

- **Average Ticket Amount** = SUM(`pos_s05_tickets` gross revenue) ÷ COUNT(`pos_s05_tickets`); Store s05 baseline is $9.17 ($4,711.37 total across 514 tickets).
- **Average Item Revenue** = SUM(`pos_s05_ticket_items` line gross) ÷ COUNT(`pos_s05_ticket_items`); Store s05 baseline is $4.26 ($4,846.00 total across 1,137 items).
- **Tender Collection Spread** = SUM(`pos_s05_tenders` gross revenue) − SUM(`pos_s05_tickets` gross revenue); Store s05 settled $5,010.89 across 497 tenders versus $4,711.37 ticket gross (+$299.52 spread).
- **Daily Z-Report Cadence** = COUNT(`pos_s05_z_reports`) ÷ distinct operational dates; exactly 2.0 per day (12 reports across 6 days).

## Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 rows; opening and closing verification queries must rely directly on `pos_s05_z_reports`, `sanitation_checks`, and `grinder_calibrations`.
- `pos_s05_z_reports` ends at 2026-08-06; reports for 2026-08-07 will not appear until post-close processing after the current 15:30:00 timestamp.
- Morning opening procedures align to `shift_templates` (9 templates, starting at 05:30, ending at 13:00) operating in the America/Los_Angeles timezone.
- `view_food_safety_log_summary_2026_08_07` has 0 rows as of 2026-08-07 15:30:00 despite 448 cumulative `temperature_readings` across the network.