# Store s06 Staff Meeting Minutes - Week Ending 2026-08-21 18:00:00

## Terminology

| Term | Definition |
| --- | --- |
| Shift Allocation | Scheduled barista coverage generated from `shift_templates` (windows between 05:30 and 13:00) stored in `shift_assignments`. |
| Temperature Check | Operational cold-holding and dairy logging captured in `temperature_readings`. |
| Sanitation Check | Surface hygiene, sanitizing bucket ppm, and station cleaning logged in `sanitation_checks`. |
| Dial-in Wastage | Espresso purged during grind adjustments, tracked in `grinder_calibrations` (range 15.0 to 38.0) and summarized in `rpt_dial_in_wastage_daily`. |

## Metrics and Formulas

- **Shift Punch Adherence** = `COUNT(time_punches.punch_id)` ÷ `COUNT(shift_assignments.assignment_id)` for `store_id = 's06'`; operational target is 1.00.
- **Average Ticket Value** = SUM(`pos_s06_tickets.total_amount`) ÷ COUNT(`pos_s06_tickets.ticket_id`); Store s06 ran at $11.03 across 1,692 tickets ($18,671.20 gross).
- **Cold Holding Excursion** = `temperature_readings.temp_value` > 40.0°F; triggers immediate relocation of milk inventory.
- **Tender Reconciled Average** = SUM(`pos_s06_tenders.amount`) ÷ COUNT(`pos_s06_tenders.tender_id`); Store s06 averaged $12.17 across 1,632 tenders ($19,869.19 gross).

## Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `PASS` | Station cleanliness or temperature within standard operational tolerances. | Yes |
| `FAIL` | Reading outside parameters; requires supervisor intervention. | No |
| `CORRECTED` | Out-of-spec metric resolved within 30 minutes of logging. | Yes |
| `ZREL` | Zero-revenue inventory release or dial-in purge. | No |

## Reporting Caveats

- Store s06 operates on `America/Los_Angeles` time; shift punches and logs spanning 05:30 to closing align to Pacific Time.
- Store s06 POS records reflect 40 completed register Z-reports (`pos_s06_z_reports`) through 2026-08-20; August 21 shifts finalize at 18:00:00.
- Water filtration maintenance was executed on 2026-08-07 and 2026-08-21 per `water_filter_changes`; dial-in waste spikes post-filter flush are expected.
- Daily food safety summary views (`view_food_safety_log_summary_2026_08_21`) record 2 completed store-level verification entries for August 21.