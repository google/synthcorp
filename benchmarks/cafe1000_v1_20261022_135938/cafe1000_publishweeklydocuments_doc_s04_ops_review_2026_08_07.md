# Store s04 Operations Review - Week Ending 2026-08-07 18:00:00

## Terminology

| Term | Definition |
| --- | --- |
| POS Raw Ticket | Register transaction record in `pos_s04_tickets` (510 records, $4,941.68 gross). |
| Z-Report | Register daily closing reconciliation in `pos_s04_z_reports` (12 rows). |
| Sanitation Check | Hygiene inspection log in `sanitation_checks` (112 network rows). |
| Temperature Reading | Equipment refrigeration check in `temperature_readings` (448 network rows). |

## Bespoke Metrics & Thresholds

- **Net Sales Variance** = SUM(`net_sales`) − SUM(`budget_amount`) from `daily_sales_summary` and `budget_lines`; network net sales logged at $47,685.81 against 5,137 receipts.
- **Average Ticket Value** = SUM(`gross_amount`) / COUNT(`ticket_id`) from `pos_s04_tickets`; operational target is $9.00 (store s04 achieved $9.69 across 510 tickets).
- **Food Safety Audit Compliance** = COUNT(`reading_id`) meeting target specs in `temperature_readings`; standard is 100% compliance across all 448 recorded readings.
- **Labor Utilization Ratio** = SUM(`net_sales`) / SUM(`regular_hours` + `overtime_hours`) via `daily_labor_summary` and `time_punches` (417 punches across 112 employees).

## Status Encodings

| Stored Value | Meaning | Counts in Weekly Totals |
| --- | --- | --- |
| `pos_s04_tickets` | Completed POS tickets at store s04 (510 records, $4,941.68). | Yes |
| `pos_s04_tenders` | Processed payment tender lines for s04 (479 records, $5,192.29). | Yes |
| `pos_s04_z_reports` | Daily register audit reports (12 records, 2026-08-01 to 2026-08-06). | Yes |
| `refunds` | Processed customer refunds across system (8 records, $24.00 total). | No |

## Reporting Caveats

- `pos_s04_z_reports` spans 2026-08-01 through 2026-08-06; transactions on 2026-08-07 remain in open sessions until end-of-day batching.
- `view_food_safety_log_summary_2026_08_07` displays 0 rows due to the 17:00:00 simulation cutoff prior to evening closing checklists.
- Net sales of $47,685.81 and tax collected of $4,056.15 reflect 5,137 receipts evaluated from 5,320 total receipts.
- Scheduled shifts and punches match exactly at 417 rows across `shift_assignments`, `time_punches`, and `break_records`.