# Store s02 Shift Handover Reference Note

## Terminology

| Term | Definition |
| --- | --- |
| Register Session | Drawer operating interval in `register_sessions` paired with `cash_drawer_counts` and `register_reconciliations`. |
| Midday Handover | Shift transition occurring at 13:00 per `shift_templates` (operating window 05:30 to 13:00). |
| Z-Report | Final register settlement summary logged in `pos_s02_z_reports` (3 records for Store s02). |
| Voided Receipt | Transaction cancelled prior to tender; tracked in `receipt_voids` (31 network rows, 0 in `refunds`). |

## Bespoke Metrics & Thresholds

- **Store s02 Average Ticket** = `pos_s02_tickets.amount` ÷ `COUNT(ticket_id)`; yields $8.44 across 124 tickets ($1,046.33 gross).
- **Tender-to-Ticket Ratio** = `COUNT(pos_s02_tenders.tender_id)` ÷ `COUNT(pos_s02_tickets.ticket_id)`; Store s02 generated 120 tenders ($1,118.60) across 124 tickets.
- **Grinder Calibration Threshold** = Calibration setting value in `grinder_calibrations`; must remain within 18.0 to 35.0.
- **Staffing Break Coverage** = `COUNT(break_records.break_id)` ÷ `COUNT(time_punches.punch_id)`; perfectly aligned at 122 breaks to 122 punches.

## Status Encodings

| Stored value | Meaning | Counts toward sales |
| --- | --- | --- |
| `CLOSED` | Session balanced and locked in `register_reconciliations`. | Yes |
| `OPEN` | Active drawer session underway as of simulation timestamp 2026-08-02 15:30:00. | Pending |
| `VOID` | Nullified ticket item in `receipt_voids` / `pos_voids_raw`; zero net charge. | No |

## Reporting Caveats

- All Store s02 Z-reports (`pos_s02_z_reports`) date to 2026-08-01; midday sessions for 2026-08-02 remain open at 15:30:00.
- Store s02 POS tenders total $1,118.60 over 120 rows, exceeding ticket base ($1,046.33 across 124 rows) due to tip/tax adjustments.
- The `refunds` table contains 0 rows system-wide; do not outer join `refunds` to resolve transaction cancellations.
- Shift scheduling follows `America/Los_Angeles` local time; shifts start at 05:30 and handover completes at 13:00.