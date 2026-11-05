# Store s07 Shift Handover Reference Note

## Terminology

| Term | Definition |
| --- | --- |
| Register Session | Active POS till window in `register_sessions` verified against `cash_drawer_counts`. |
| Z-Report | Final end-of-day register balancing record logged in `pos_s07_z_reports`. |
| Shift Template | Scheduled shift boundary in `shift_templates` spanning start times from 05:30 to 13:00. |
| Grinder Calibration | Dial tolerance check recorded in `grinder_calibrations` for brew consistency. |

## Operational Formulas and Thresholds

- **Net Ticket Sales** = SUM(`pos_s07_tickets.amount`); store s07 generated $820.30 across 90 tickets (average ticket $9.11).
- **Tendered Revenue** = SUM(`pos_s07_tenders.amount`); store s07 recorded $890.03 across 88 settled tenders (average tender $10.11).
- **Basket Item Sales** = SUM(`pos_s07_ticket_items.amount`); store s07 recorded 203 item lines totaling $844.25 (average item $4.16).
- **Grinder Dial Threshold** = Calibration setting in `grinder_calibrations` must sit strictly between 18.0 and 35.0.

## Handover Coverage and Midday Operational State

| Metric / Area | Stored Count | Operational Window / Value | Table Source |
| --- | --- | --- | --- |
| Deployed Registers | 18 units | Network-wide operational | `registers` |
| Shift Templates | 9 templates | 05:30 to 13:00 | `shift_templates` |
| Sanitation Checks | 32 records | 2026-08-01 to 2026-08-02 | `sanitation_checks` |
| Temperature Readings | 128 readings | Active through midday | `temperature_readings` |
| Waste Log Entries | 9 records | Active period | `waste_log` |

## Reporting Caveats

- Store s07 operates under `America/Los_Angeles` local time; do not aggregate transactions or punches across UTC date boundaries.
- As of midday handover (2026-08-02 15:30:00), the 2 records in `pos_s07_z_reports` cover 2026-08-01; midday sessions remain open until store close.
- Exactly 1 sync error exists in `pos_sync_errors`; audit local register session tallies against `pos_s07_tenders` before finalizing drawer counts.
- Staff coverage validation requires cross-referencing `time_punches` (122 rows) and `break_records` (122 rows) against `shift_assignments` (122 rows).