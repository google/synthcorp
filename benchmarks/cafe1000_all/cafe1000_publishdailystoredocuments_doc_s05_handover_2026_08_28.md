# Store s05 Shift Handover Reference Note

Operational handover guide for store `s05` covering register sessions, staffing coverage, and midday operational logs as of 2026-08-28 15:30:00 (America/Los_Angeles).

## Terminology

| Term | Definition |
| --- | --- |
| Register Session | Operational drawer window in `register_sessions` bounded by an opening cash count and closing reconciliation. |
| Z-Report | Final end-of-day register balancing report stored in `pos_s05_z_reports` (54 runs through 2026-08-27). |
| Midday Handover | Transition between morning open (`05:30`) and afternoon shift template (`13:00`) in `shift_templates`. |
| Cash Variance | Discrepancy logged in `int_cash_variances` between drawer count and expected tender totals. |

## Bespoke Metric Formulas & Thresholds

- **Average Ticket Amount** = `SUM(total_amount)` ÷ `COUNT(ticket_id)` from `pos_s05_tickets`; store `s05` baseline is $11.75 across 2,322 tickets ($27,288.69 total revenue).
- **Item Sales Yield** = `SUM(item_amount)` ÷ `COUNT(item_id)` in `pos_s05_ticket_items`; baseline is $4.57 across 6,140 items ($28,039.65 gross).
- **Tender Realization** = `SUM(tender_amount)` ÷ `COUNT(tender_id)` in `pos_s05_tenders`; baseline is $12.90 across 2,248 tenders ($28,991.36 total).
- **Drawer Balancing Tolerance** = Discrepancy evaluated in `register_reconciliations`; network variance threshold is -$0.09 average across 360 events in `int_cash_variances`.

## Status Code Encodings

| Stored value | Meaning | Counts toward sales |
| --- | --- | --- |
| `05:30` | Opening shift template start window in `shift_templates`. | No |
| `13:00` | Midday shift handover template start window in `shift_templates`. | No |
| `Z_REPORT` | Closed register batch report in `pos_s05_z_reports` (54 records). | Yes |
| `SYNC_ERR` | POS communication error flagged in `pos_sync_errors` (13 network events). | No |

## Reporting Caveats

- `pos_s05_z_reports` records exist through 2026-08-27; the current operating day 2026-08-28 remains open in `register_sessions` until closing drawer balancing.
- Morning and midday staffing must match `shift_assignments` (1,682 total scheduled shifts network-wide) with reciprocal records in `time_punches` and `break_records`.
- Midday shift handovers do not generate intermediate Z-reports; interim balancing uses midday drawer counts without closing register sessions.
- System POS synchronization errors (13 total logged in `pos_sync_errors`) must be cleared prior to 15:30:00 audit execution.