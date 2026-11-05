# Store s06 Staff Meeting Minutes - Week Ending 2026-08-28 18:00:00

## Terminology

| Term | Definition |
| --- | --- |
| Shift Allocation | Roster schedule recorded in `shift_assignments` matched to `shift_templates` (templates start between 05:30 and 13:00). |
| Temperature Check Log | Storage and dairy cooling audit entry logged in `temperature_readings` (1,793 total records logged system-wide). |
| Sanitation Check | Food-contact surface and station cleaning entry recorded in `sanitation_checks` (448 total records). |
| Register Z-Report | End-of-day register balancing report in `pos_s06_z_reports` (54 total runs for store s06). |

## Metric Formulas and Thresholds

- **Shift Punch Fulfillment** = COUNT(`time_punches.punch_id`) ÷ COUNT(`shift_assignments.assignment_id`); network tracked 1,682 shift assignments against 1,682 time punches.
- **Store Average Ticket** = SUM(`pos_s06_tickets.gross_amount`) ÷ COUNT(`pos_s06_tickets.ticket_id`); store s06 baseline is $11.83 across 2,240 tickets ($26,491.22 gross volume).
- **Tender Realization Rate** = SUM(`pos_s06_tenders.amount`) ÷ SUM(`pos_s06_tickets.gross_amount`); store s06 logged $28,228.43 across 2,166 tenders against $26,491.22 ticket gross.
- **Grinder Calibration Threshold** = ABS(`grinder_calibrations.calibration_value`); valid range spans 15.0 to 38.0 across 450 system logs.

## Operational Encodings

| Stored Value | Meaning | Counts Toward Operations |
| --- | --- | --- |
| `05:30` | Earliest morning shift template start time in `shift_templates`. | Yes |
| `13:00` | Latest afternoon shift template start time in `shift_templates`. | Yes |
| `America/Los_Angeles` | Timezone configured for store s06 in `stores` and `dim_store`. | Yes |

## Reporting Caveats

- Store s06 register data runs from 2026-08-01 through 2026-08-27 across 54 Z-reports; records for 2026-08-28 post after the 17:00:00 simulation timestamp.
- Water filtration tracking via `water_filter_changes` began on 2026-08-07 (64 total records network-wide), omitting early August log dates.
- Table `temperature_excursions` contains 0 rows; out-of-spec logs must be filtered directly from `temperature_readings`.
- Store s06 ticket item gross is $27,264.55 across 5,989 items, differing from ticket totals due to line modifiers ($23,690.25 total system-wide).