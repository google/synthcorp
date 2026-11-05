# Store s05 Opening and Closing Checklist Reference

## Terminology

| Term | Definition |
| --- | --- |
| Z-Report | End-of-day register settlement record logged in `pos_s05_z_reports` (36 rows). |
| Drawer Count | Physical cash audit stored in `cash_drawer_counts` (342 enterprise rows). |
| Dial-in Wastage | Espresso grind adjustment recorded in `grinder_calibrations` (range 15.0 to 38.0). |
| Sanitation Check | Hygiene inspection logged in `sanitation_checks` (304 rows, 2026-08-01 to 2026-08-19). |

## Metrics

- **Store s05 Average Ticket** = SUM(`gross_amount`) ÷ COUNT(`ticket_id`) from `pos_s05_tickets`; evaluates to $10.68 across 1,516 tickets ($16,196.37 total gross).
- **Tender Variance Ratio** = (SUM(`amount`) from `pos_s05_tenders` − SUM(`gross_amount`) from `pos_s05_tickets`) ÷ SUM(`gross_amount`); compares $17,149.53 (1,465 tenders) to $16,196.37.
- **Cash Reconciliation Variance** = SUM(`variance_amount`) from `int_cash_variances`; totals -$23.00 across 198 records (average -$0.12).
- **Checklist Task Coverage** = COUNT(`task_id`) from `store_task_completions` ÷ COUNT(`template_id`) from `store_task_templates` (12 templates active).

## Status Encodings

| Stored value | Meaning | Counts |
| --- | --- | --- |
| `ZREL` | Zero-balance release status verified in daily audit views (`view_member_zrel_count_*`). | Yes |

## Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 rows; verify physical task execution using `sanitation_checks` (304 rows) and `temperature_readings` (1,217 rows).
- All store timestamps operate under `America/Los_Angeles`; operational checklist shifts derive from `shift_templates` spanning 05:30 to 13:00.
- `pos_s05_z_reports` covers 2026-08-01 through 2026-08-18 with exactly 36 records (2 balanced settlement reports per operating day).
- Water filter replacement routines are limited to 32 entries logged between 2026-08-07 and 2026-08-14.