# Store s05 Staff Meeting Minutes - Week Ending 2026-08-14 18:00:00

## Terminology

| Term | Definition |
| --- | --- |
| Dial-in shot | Grinder extraction calibration logged in `grinder_calibrations` (target parameters range 16.0 to 38.0). |
| Shift allocation | Scheduled barista coverage generated from `shift_templates` (operating bounds 05:30 to 13:00) into `shift_assignments`. |
| Inventory waste | Discarded beans, dairy, or prep recorded in `waste_log` (57 total network entries) and summarized in `ops_mart_waste_daily`. |
| Register reconciliation | End-of-day register balancing recorded in `pos_s05_z_reports` (26 store z-reports filed). |

## Bespoke Metrics

- **Dial-in wastage rate** = SUM(`waste_log.waste_qty`) WHERE `waste_reason = 'DIAL_IN'` ÷ SUM(`fct_inventory_movements.quantity`), monitored daily via `rpt_dial_in_wastage_daily`.
- **Shift comp ratio** = SUM(`pos_discounts_raw.discount_amt`) ÷ SUM(`pos_s05_tickets.gross_amount`), tracked in `rpt_shift_comp_ratio_daily` (chain-wide gross $1,152.98 across 48 store days, averaging $24.02).
- **Grinder calibration variance** = `grinder_calibrations.setting_value` − baseline recipe target, strictly bounded between 16.0 and 38.0.
- **Labor schedule adherence** = COUNT(`fct_time_punches.punch_id`) ÷ COUNT(`shift_assignments.assignment_id`), reconciling 852 actual time punches against assigned shifts.

## Status Encodings

| Stored value | Meaning | Counts toward labor hours |
| --- | --- | --- |
| `ACTIVE` | Barista clocked in on register or bar (`time_punches` status) | Yes |
| `MEAL_BREAK` | Recorded unpaid meal period (`break_records` count: 852) | No |
| `TIME_OFF` | Approved staff leave request (`time_off_requests` volume: 9) | No |
| `LOGGED_WASTE` | Approved dial-in or spoiled inventory dump (`waste_log`) | No |

## Reporting Caveats

- Store s05 ticket sales (`pos_s05_tickets`: 1,077 tickets, gross revenue $11,107.79, average ticket $10.31) cover 2026-08-01 through 2026-08-13; final 2026-08-14 records reside in `stg_pos_tickets`.
- Tender records for store s05 total 1,040 transactions for $11,744.56 (`pos_s05_tenders`), reflecting split payments over 1,077 gross tickets.
- Weekly inventory variances evaluate against `stock_counts` taken between 2026-08-07 and 2026-08-14 (128 total count entries).
- All scheduled shifts must adhere to standard template windows running from 05:30 to 13:00.