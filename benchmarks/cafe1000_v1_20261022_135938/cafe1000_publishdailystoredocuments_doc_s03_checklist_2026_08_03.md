# Store s03 Opening and Closing Checklist Reference

## Terminology

| Term | Definition |
| --- | --- |
| `pos_s03_z_reports` | POS settlement report sealing register sessions at closing. |
| `cash_drawer_counts` | Physical cash audit records taken at register open and close. |
| `grinder_calibrations` | Extraction speed checks for espresso grinders (valid range: 18.0–35.0). |
| `sanitation_checks` | Shift cleaning checklists logged across operating dates. |

## Metrics and Thresholds

- **Total Tender Settled** = SUM(`pos_s03_tenders.amount`); s03 total is $1,675.56 across 158 rows (average ticket $10.60).
- **Register Ticket Total** = SUM(`pos_s03_tickets.total_amount`); s03 total is $1,559.00 across 162 tickets (average ticket $9.62).
- **Itemized Sales Value** = SUM(`pos_s03_ticket_items.amount`); s03 total is $1,599.00 across 373 line items (average ticket $4.29).
- **Grinder Calibration Threshold** = `grinder_calibrations.calibration_value`; must remain between 18.0 and 35.0 seconds.

## Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 rows; opening and closing verification relies on `pos_s03_z_reports` (4 rows) and `sanitation_checks` (48 rows network-wide).
- The 4 Z-reports for store s03 span 2026-08-01 to 2026-08-02; 2026-08-03 settlement remains open as of simulation time 2026-08-03 15:30:00 (`America/Los_Angeles`).
- Total settled tenders ($1,675.56 across 158 tenders) exceed ticket gross totals ($1,559.00 across 162 tickets) due to tips or tender surcharges.
- Equipment monitoring operates concurrently via 192 `temperature_readings` and 48 `sanitation_checks` between 2026-08-01 and 2026-08-03.