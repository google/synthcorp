# Store s06 Staff Meeting Minutes - Week Ending 2026-08-14 18:00:00

Review of store s06 barista shift schedules, station sanitation logs, cold storage temperature checks, and register performance.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Shift Template | Scheduled slot configured in `shift_templates` (earliest start 05:30, latest 13:00). |
| Sanitation Check | Routine station cleanliness audit recorded in `sanitation_checks`. |
| Temperature Log | Refrigeration reading stored in `temperature_readings` (target cold-hold ≤ 4.0°C). |
| Z-Report | POS end-of-day register reconciliation recorded in `pos_s06_z_reports`. |

## 2. Metrics

- **Shift Punch Compliance** = COUNT(`fct_time_punches.punch_id`) ÷ COUNT(`shift_assignments.assignment_id`), tracked against the 852 scheduled shifts.
- **Cold-Hold Excursion Rate** = COUNT(`temperature_readings.reading_id`) WHERE `temp_c > 4.0` ÷ COUNT(`reading_id`); evaluated over 896 chain-wide logs.
- **Grinder Calibration Setting** = AVG(`grinder_calibrations.setting_value`); maintained within the observed range of 16.0 to 38.0 across 226 calibration events.
- **Register Tender Capture** = SUM(`pos_s06_tenders.amount`) across 1,032 transactions ($11,912.73 gross) against 1,067 tickets ($11,235.44 gross).

## 3. Status encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `PASS` | Station cleanliness or temperature within standard limit. | Yes |
| `FAIL` | Excursion or non-compliant station hygiene requiring action. | No |
| `FLAGGED` | Calibration or mechanical adjustment pending. | No |
| `RESOLVED` | Corrective maintenance verified by shift supervisor. | Yes |

## 4. Reporting caveats

- `pos_s06_z_reports` contains 26 rows covering 2026-08-01 through 2026-08-13; final evening tallies for 2026-08-14 remain unbatched past the 17:00:00 snapshot.
- Store sanitation reviews must account for the 2026-08-10 10:00:00 health inspection, which logged 3 records in `inspection_findings`.
- Store s06 ticket lines total 2,581 items ($11,575.50 gross); modifier additions must be joined via `receipt_line_modifiers` rather than raw ticket items.
- All scheduled shift records map to 9 base templates; overnight maintenance allocations do not appear in `sched_shifts`.