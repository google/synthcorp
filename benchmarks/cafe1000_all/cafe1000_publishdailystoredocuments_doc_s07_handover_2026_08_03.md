# Store s07 Shift Handover Reference Note

Operational snapshot through 2026-08-03 15:30:00 across active store systems and register sessions.

## Terminology

| Term | Definition |
| --- | --- |
| Shift Handover | Midday operational transfer of register sessions, drawer counts, and staffing coverage. |
| Register Session | Active POS checkout period logged in `register_sessions` tied to terminal configurations. |
| Z-Report | Final end-of-day register reconciliation record (`pos_s07_z_reports`, `pos_z_reports`). |
| Tender | Settlement record in `pos_s07_tenders` capturing drawer payments. |

## Bespoke Metric Formulas & Thresholds

- **Store s07 Net Revenue**: SUM(`pos_s07_tickets.gross_amount`) = $1,596.65 across 176 tickets (average ticket $9.07).
- **Store s07 Tender Variance**: SUM(`pos_s07_tenders.amount`) - SUM(`pos_s07_tickets.gross_amount`) ($1,709.27 vs. $1,596.65 across 170 tender lines, averaging $10.05).
- **Item Sales Intensity**: COUNT(`pos_s07_ticket_items`) / COUNT(`pos_s07_tickets`) = 387 items / 176 tickets (2.20 items/ticket; total line revenue $1,645.50 at $4.25 average).
- **Grinder Calibration Range**: `grinder_calibrations` must sit between 18.0 and 35.0 (48 recorded calibration events).

## Status Encodings

| Stored Value | Meaning | Counts Toward Shift Active |
| --- | --- | --- |
| `pos_s07_z_reports` | Generated Z-Report batch (4 store records logged 2026-08-01 to 2026-08-02). | No |
| `America/Los_Angeles` | Base store operating timezone across all 20 store locations and schedules. | Yes |
| `ACTIVE` | Configured POS hardware terminals (18 rows in `pos_terminal_configs`). | Yes |
| `OPEN` | Unreconciled midday session prior to daily batch export. | Yes |

## Reporting Caveats

- Store s07 closed reports show 4 Z-reports logged covering 2026-08-01 through 2026-08-02; mid-shift records for 2026-08-03 remain in open register sessions.
- Company-wide register sessions total 54 rows across 18 registers; Store s07 reflects 176 tickets and 387 ticket items.
- Across the network, `pos_sync_errors` records 2 active synchronization faults requiring midday POS export monitoring.
- Scheduled labor records contain 122 `sched_shifts`, 122 `sched_time_clock` entries, and 122 `sched_breaks` across 112 active employees.