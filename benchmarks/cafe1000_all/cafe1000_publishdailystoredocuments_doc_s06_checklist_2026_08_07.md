# Store s06 Operational Checklist & Settlement Reference

Operational state for store s06 (America/Los_Angeles) across the active window 2026-08-01 through 2026-08-07 as of 2026-08-07 15:30:00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Z-Report | Final register settlement report produced at shift/day close; logged in `pos_s06_z_reports`. |
| Opening Float | Base cash drawer balance set before opening; recorded in `cash_drawer_counts`. |
| Dial-In Routine | Morning grinder adjustment verifying extraction limits; logged in `grinder_calibrations`. |
| Sanitation Check | Routine hygiene audit recorded across active operational units in `sanitation_checks`. |

## 2. Bespoke Metrics & Verification Formulas

- **Drawer Variance** = `cash_drawer_counts.actual_amount` − `cash_drawer_counts.expected_amount`; threshold is exactly $0.00.
- **Z-Report Settlement Gap** = SUM(`pos_s06_tenders.amount`) − SUM(`pos_s06_tickets.total_amount`); across 465 tickets ($4,179.98) and 447 tenders ($4,430.68), net tender excess reflects recorded gratuity and tax additions.
- **Grinder Calibration Threshold** = `grinder_calibrations.setting`; must sit between 18.0 and 38.0 inclusive.
- **Morning Sanitation Pass Rate** = COUNT(`sanitation_checks.id`) completed prior to the 05:30 shift template start.

## 3. Status Code Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `BALANCED` | Register drawer matches tender reconciliation exactly | Yes |
| `DISCREPANCY` | Drawer count differs from expected tender sum | No |
| `VERIFIED` | Manager verified opening cash float and sanitation logs | Yes |
| `PENDING` | Shift unclosed or reconciliation record incomplete | No |

## 4. Reporting Caveats

- `pos_s06_z_reports` contains 12 records covering 2026-08-01 through 2026-08-06; closing Z-reports for 2026-08-07 have not posted as of simulation time 15:30:00.
- `store_tasks` and `store_task_completions` contain 0 rows; checklist execution must be audited via `sanitation_checks` (112 system rows), `temperature_readings` (448 rows), and `grinder_calibrations` (112 rows).
- Opening shifts align to `shift_templates` starting at 05:30; checklists timestamped after 06:00 represent late openings.
- Total recorded items for s06 in `pos_s06_ticket_items` equals 999 records ($4,326.25 gross) across 465 tickets.