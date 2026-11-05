# Store s05 Staff Meeting Minutes - Week Ending 2026-08-21 18:00:00

Operational baseline for Store s05 across 1,707 tickets ($18,672.07 gross sales, avg ticket $10.94) and 40 Z-reports through 2026-08-20.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Dial-in Shot | Espresso calibration pull recorded in `grinder_calibrations`; extraction window is 15.0 to 38.0 seconds. |
| Shift Allocation | Scheduled staffing block in `shift_assignments` originating from `shift_templates` (05:30 to 13:00). |
| Waste Entry | Ingredient volume discarded and logged in `waste_log` (73 total chain records). |
| Comp Ratio | Daily beverage allowance tracked via `rpt_shift_comp_ratio_daily` (112 reporting rows). |

## 2. Operational Metrics

- **Dial-in Wastage** = SUM(`waste_log.quantity`) WHERE `waste_reason = 'DIAL_IN'`; evaluated against espresso hopper grind calibration runs.
- **Store S05 Net Sales** = SUM(`pos_s05_tickets.gross_amount`) − SUM(`refunds.amount`); POS s05 generated $18,672.07 across 1,707 tickets.
- **Tender Balance Ratio** = SUM(`pos_s05_tenders.amount`) ÷ SUM(`pos_s05_tickets.gross_amount`); s05 tenders total $19,785.68 across 1,649 records.
- **Shift Labor Hours** = SUM(`time_punches.duration`) across 1,295 shift assignment records matching scheduled start times.

## 3. Status and Event Encodings

| Stored value | Meaning | Counts toward labor / sales |
| --- | --- | --- |
| `ACTIVE` | Barista clocked in on floor via `time_punches` (1,295 records). | Yes |
| `BREAK` | Scheduled partner rest interval logged in `break_records`. | Yes |
| `APPROVED` | Granted leave logged under `time_off_requests` (11 records). | No |
| `ZREL` | Zero-revenue promotional or comp beverage receipt. | No |

## 4. Reporting Caveats

- Store s05 operates strictly in `America/Los_Angeles`; open shifts begin at 05:30 and close templates run through 13:00.
- Meeting review encompasses 1,707 POS tickets and 4,238 ticket items; raw POS transactions are closed through 2026-08-20.
- Grinder calibration values outside the 15.0–38.0 range represent invalid extractions that must post to `waste_log`.
- POS reconciliation relies on 40 Z-reports (`pos_s05_z_reports`); mid-day till adjustments do not create closing entries.