# Store s01 Shift Handover Reference

## Terminology

| Term | Definition |
| --- | --- |
| Register Session | Shift partition in `register_sessions` tied to terminal configs; reconciled via `register_reconciliations`. |
| Z-Report | End-of-shift register settlement logged in `pos_s01_z_reports` (39 reports through 2026-08-13). |
| Shift Window | Morning open at 05:30 through midday changeover at 13:00 per `shift_templates`. |
| Dial-in Wastage | Grinder adjustments logged in `grinder_calibrations` (operational setting range 16.0 to 38.0). |

## Metrics and Thresholds

- **Session Tender Total** = SUM(`pos_s01_tenders.amount`); Store s01 baseline is $18,583.87 across 1,632 tender records.
- **Average Ticket Size** = SUM(`pos_s01_tickets.amount`) ÷ COUNT(`pos_s01_tickets.ticket_id`); Store s01 benchmark is $10.33 across 1,682 tickets ($17,376.10 gross).
- **Line Attach Rate** = COUNT(`pos_s01_ticket_items.item_id`) ÷ COUNT(`pos_s01_tickets.ticket_id`); Store s01 ratio is 2.38 items/ticket (4,009 items over 1,682 tickets; $17,889.25 gross).
- **Staffing Coverage Ratio** = COUNT(`time_punches.punch_id`) ÷ COUNT(`shift_assignments.assignment_id`); network ratio is 1.00 (852 punches matching 852 assignments).

## Status Encodings

| Stored Value | Meaning | Counts Toward Sales |
| --- | --- | --- |
| `ZREL` | Reconciled register batch closed against cash drawer | Yes |
| `PAID` | Completed transaction tender record in `pos_s01_tenders` | Yes |
| `ACTIVE_L2` | Active midday coverage tier under `dim_status_code` | No |
| `VOID` | Cancelled line recorded in `receipt_voids` (210 chain rows) | No |

## Reporting Caveats

- Simulation cutoff is 2026-08-14 15:30:00; `pos_s01_z_reports` contains 39 closed reports through 2026-08-13, with August 14 midday sessions pending closing.
- All store timestamps evaluate under `America/Los_Angeles`; morning shift templates open at 05:30 and midday transition occurs at 13:00.
- Across all 18 chain registers, `register_sessions`, `cash_drawer_counts`, and `register_reconciliations` maintain 1:1 parity at 252 rows each.
- Chain-wide refunds (24 rows, $104.00) and raw voids (183 `pos_voids_raw` rows) must be excluded from gross ticket sales aggregations.