# Employee Handbook & Shift Policy Reference

Operational baseline across 20 stores, 112 active employees, and 6 job roles as of 2026-08-01 04:00:00.

## Terminology

| Term | Definition |
| --- | --- |
| Shift Drink (ZCOMP) | One complimentary standard beverage per barista per worked shift, rung on POS under discount code `ZCOMP`. |
| Meal Break | 30-minute unpaid break mandated for any shift scheduled over 5.0 hours. Logged in `break_records`. |
| Rest Break | 10-minute paid break accrued per 4.0 hours worked. Taken on the clock without clocking out. |
| Tardy Punch | Any punch-in recorded more than 5 minutes past the assigned `shift_templates` start time. |

## Metrics and Thresholds

- **Tardy Rate** = COUNT(`time_punches` WHERE `punch_in > scheduled_start + 5 minutes`) ÷ COUNT(`shift_assignments`). Threshold: > 0.05 triggers an attendance review.
- **Meal Compliance** = COUNT(`break_records` WHERE `break_type = 'MEAL'` AND `duration_minutes >= 30`) ÷ COUNT(`shift_assignments` WHERE `duration_hours > 5.0`). Standard: 1.00.
- **ZCOMP Quota Rate** = COUNT(`receipt_lines` WHERE `discount_code = 'ZCOMP'`) ÷ COUNT(`shift_assignments` WHERE `role = 'Barista'`). Allowed limit: exactly 1.0 per barista per shift.
- **Safety Incident Rate** = COUNT(`incident_reports`) per 100 scheduled shifts. Standard threshold: 0.

## Policy and Category Encodings

| Stored value | Meaning | Counts toward worked hours |
| --- | --- | --- |
| `REGULAR` | Active worked shift on floor or roastery. | Yes |
| `MEAL` | Unpaid 30-minute meal period. | No |
| `REST` | Paid 10-minute rest break. | Yes |
| `ZCOMP` | Register discount code for barista shift drink. | N/A (POS discount) |

## Reporting Caveats

- All 20 stores are set to `America/Los_Angeles`; shift punch times evaluate against store local time, not UTC.
- Across 112 employees, `time_punches`, `break_records`, `shift_assignments`, and `incident_reports` currently contain 0 rows; zero counts reflect missing operational logs rather than perfect compliance.
- 9 `shift_templates` govern store scheduling (earliest start 05:30, latest 13:00); shifts crossing midnight split hours between dates.
- Active pay periods span 2026-08-17 to 2026-08-31; punches prior to 2026-08-17 cannot be matched to current `pay_periods`.