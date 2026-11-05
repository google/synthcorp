# Store s08 Opening and Closing Checklist Operational Reference

## Terminology

| Term | Definition |
| --- | --- |
| Z-Report | End-of-day register settlement record in `pos_s08_z_reports`, totaling 40 rows from 2026-08-01 to 2026-08-20. |
| Drawer Count | Cash drawer audit logged per register session in `cash_drawer_counts` (378 network rows). |
| Sanitation Check | Routine hygiene audit recorded in `sanitation_checks` (336 network rows between 2026-08-01 and 2026-08-21). |
| Shift Template | Scheduled operating coverage defined in `shift_templates` spanning 05:30 through 13:00. |

## Settlement and Checklist Metrics

- **Store Register Tender Total** = SUM(`amount`) in `pos_s08_tenders`; s08 generated $20,924.98 across 1,763 transactions (mean $11.87).
- **Z-Report Settlement Gross** = SUM(`gross_amount`) in `pos_s08_z_reports`; evaluated across 40 closings against $19,621.89 ticket gross (1,823 tickets in `pos_s08_tickets`).
- **Cash Drawer Variance** = `counted_amount` − `expected_amount` in `int_cash_variances`; network variance totals -$18.00 across 234 records (mean -$0.08).
- **Dial-in Calibration Range** = Setting logged in `grinder_calibrations` during opening routine, bounded between 15.0 and 38.0 across 338 records.

## Checklist Encodings and Templates

| Stored Value | Meaning | Counts Toward Completion |
| --- | --- | --- |
| `05:30` | Opening shift start time in `shift_templates` (9 templates). | Yes |
| `13:00` | Midday shift start time in `shift_templates`. | Yes |
| `store_task_templates` | Checklist template catalog (12 operational templates defined). | Yes |
| `pos_terminal_configs` | Configured physical terminals (18 network terminal records). | Yes |

## Reporting Caveats

- Individual operational checklist completions cannot be queried from `store_tasks` or `store_task_completions` as both tables contain 0 rows; verify execution via `pos_s08_z_reports` and `sanitation_checks`.
- Store s08 generated 40 Z-reports across 20 operating dates (2026-08-01 to 2026-08-20), representing exactly two terminal settlements per operating day.
- Shift timing and register operational windows are logged under timezone `America/Los_Angeles`.
- The current database state cut is 2026-08-21 15:30:00, but `pos_s08_z_reports` are populated only through 2026-08-20.