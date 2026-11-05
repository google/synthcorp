# Store s05 Checklist & Register Settlement Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| Z-Report | End-of-day register balancing summary stored in `pos_s05_z_reports` (40 rows). |
| Drawer Count | Cash drawer audit captured in `cash_drawer_counts` (378 chain records). |
| Sanitation Check | Food safety and routine hygiene log in `sanitation_checks` (336 chain records). |
| Dial-In | Grinder calibration adjustment recorded in `grinder_calibrations` (338 records). |

## 2. Bespoke Metrics & Formulas

- **Tender Variance** = SUM(`pos_s05_tenders.amount`) − SUM(`pos_s05_tickets.amount`); baseline variance is $1,113.61 across 1,649 tenders ($19,785.68) and 1,707 tickets ($18,672.07).
- **Average Ticket** = SUM(`pos_s05_tickets.amount`) ÷ COUNT(`pos_s05_tickets.ticket_id`); baseline is $10.94 across 1,707 tickets.
- **Average Item Price** = SUM(`pos_s05_ticket_items.amount`) ÷ COUNT(`pos_s05_ticket_items.item_id`); baseline is $4.53 across 4,238 records ($19,182.50 gross).
- **Grinder Calibration Threshold** = `grinder_calibrations.setting_value`; acceptable dial-in limits range from 15.0 to 38.0.

## 3. Status Encodings

| Stored value | Meaning | Counts toward settlement |
| --- | --- | --- |
| `ZREL` | Register release verification code in settlement views. | Yes |
| `CLOSED` | Finalized register shift in `register_sessions` (378 records). | Yes |
| `RECONCILED` | Balanced register drawer in `register_reconciliations` (378 records). | Yes |

## 4. Reporting Caveats

- Store s05 runs in `America/Los_Angeles`; opening shifts start at 05:30 as defined in `shift_templates`.
- `pos_s05_z_reports` contains 40 rows ending 2026-08-20; the 2026-08-21 cycle is unclosed at simulation timestamp 15:30:00.
- `store_tasks` and `store_task_completions` contain 0 rows; task compliance relies directly on `store_task_templates` (12 rows), `sanitation_checks` (336 rows), and `temperature_readings` (1,345 rows).
- Sanitation and temperature verification ranges span 2026-08-01 through 2026-08-21 across 18 active registers.