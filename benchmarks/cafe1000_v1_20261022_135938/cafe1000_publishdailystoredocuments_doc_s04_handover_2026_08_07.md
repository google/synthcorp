# Store s04 — Shift Handover Reference Note

Store s04 shift handover metrics and session states through simulation timestamp 2026-08-07 15:30:00 (America/Los_Angeles).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | Active or closed drawer lifecycle in `register_sessions` (126 chain-wide records, 2026-08-01 to 2026-08-07). |
| POS Ticket | Order transaction in `pos_s04_tickets` (510 records, $4,941.68 gross revenue). |
| Z-Report | Final end-of-day register reconciliation in `pos_s04_z_reports` (12 records through 2026-08-06). |
| Shift Template | Scheduled staffing coverage block with start bounds between 05:30 and 13:00. |

## 2. Bespoke Metric Formulas & Thresholds

- **s04 Average Ticket** = SUM(`pos_s04_tickets.gross_revenue`) ÷ COUNT(`pos_s04_tickets.id`). Stored ground truth is $9.69 across 510 tickets ($4,941.68 total).
- **s04 Items Per Ticket** = COUNT(`pos_s04_ticket_items.id`) ÷ COUNT(`pos_s04_tickets.id`). Stored baseline is 2.30 items (1,174 items across 510 tickets, totaling $5,086.50).
- **s04 Average Tender Amount** = SUM(`pos_s04_tenders.amount`) ÷ COUNT(`pos_s04_tenders.id`). Stored baseline is $10.84 (479 tenders totaling $5,192.29).
- **Grinder Calibration Threshold** = Target extraction dial setting stored between 18.0 and 38.0 in `grinder_calibrations` (112 logs).

## 3. Register & Shift Encodings

| Stored value | Meaning | Counts toward sales |
| --- | --- | --- |
| `pos_s04_tickets` | Standard fulfilled customer POS sale (510 rows). | Yes |
| `receipt_voids` | Cancelled pre-tender transaction line (106 chain rows). | No |
| `refunds` | Counter return reversal (8 chain rows, $24.00 total). | No |
| `pos_sync_errors` | Unsynchronized terminal payload (2 chain rows). | No |

## 4. Reporting Caveats

- End-of-day Z-reports (`pos_s04_z_reports`) exist strictly through 2026-08-06 (12 records); midday shifts on 2026-08-07 rely on active un-reconciled drawer tallies.
- Third-party delivery dispatches for s04 (via DoorDash and Uber Eats) reconcile outside store cash drawers via `dd_orders` (383 rows) and `ue_orders` (373 rows).
- Midday food safety audits on 2026-08-07 have 0 logged entries in `view_food_safety_log_summary_2026_08_07`.
- Staffing time clock events map 360 punches in `sched_time_clock` across 417 total assigned shifts in `shift_assignments`.