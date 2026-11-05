# Store s01 Staff Meeting Minutes - Week Ending 2026-08-14 18:00:00

Store s01 operational review covering barista shift allocations, customization training, dial-in consistency, and service metrics through 2026-08-14 17:00:00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Shift Assignment | Scheduled work block in `shift_assignments` (template span 05:30 to 13:00). |
| Dial-In | Grinder calibration recorded in `grinder_calibrations`; valid grind settings range from 16.0 to 38.0. |
| Modifier Attachment | Add-on customization line item captured in `receipt_line_modifiers` (19,017 network rows, $14,050.90). |
| Comp Ratio | Daily complimentary or voided beverage ratio logged in `rpt_shift_comp_ratio_daily`. |

## 2. Bespoke Metric Formulas and Thresholds

- **Store s01 POS Average Ticket** = `SUM(pos_s01_tickets.gross_revenue)` / `COUNT(pos_s01_tickets.ticket_id)`. Yields $10.33 across 1,682 tickets ($17,376.10 total).
- **Modifier Item Price Average** = `SUM(modifier_options.price)` / `COUNT(modifier_options.id)`. Threshold standard is $0.70 across 11 options ($7.70 base total).
- **Dial-In Waste Cost** = Measured daily via `rpt_dial_in_wastage_daily` per register calibration event.
- **Shift Comp Allowable** = Stored metric in `rpt_shift_comp_ratio_daily`; across 48 network records, comp transactions total $1,152.98 (average ticket $24.02).

## 3. Status and Operational Encodings

| Stored Value | Meaning | Counts |
| --- | --- | --- |
| `05:30` | Earliest morning shift template start in `shift_templates`. | Yes |
| `13:00` | Mid-day shift template start in `shift_templates`. | Yes |
| `America/Los_Angeles` | Local store operating timezone for `stores` and `sched_locations`. | Yes |
| `ZREL` | Zero-release promotional line tracked via `view_member_zrel_count_2026_08_14`. | No |

## 4. Reporting Caveats

- Store s01 POS item records (`pos_s01_ticket_items`: 4,009 rows, $17,889.25) exceed ticket gross ($17,376.10) prior to tender reconciliation across 1,632 tender rows ($18,583.87).
- Shift hours in `stg_sched_time_clock` show 374 staged punches with $0.00 gross payroll amount.
- Staff training completions reflect 10 completed sessions for course modules up to 2026-08-07 15:00:00.
- Daily sanitation checks for the store span 2026-08-01 through 2026-08-14 without missing logs.