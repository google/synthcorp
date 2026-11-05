# Store s01 Shift Handover Reference Note

Operational snapshot as of 2026-08-02 15:30:00 for Store s01 (`America/Los_Angeles`).

## Terminology

| Term | Definition |
| --- | --- |
| Register Session | Active cashier drawer assignment in `register_sessions` mapped to store terminal configs. |
| Z-Report | POS terminal end-of-run financial reconciliation stored in `pos_s01_z_reports`. |
| Midday Turnover | Handover window transitioning morning shifts (05:30) to afternoon shifts (13:00). |
| Cash Drawer Count | Physical currency audit recorded in `cash_drawer_counts` against `register_reconciliations`. |

## Handover Metrics & Formulas

- **Average Ticket Amount** = `SUM(pos_s01_tickets.total)` / `COUNT(pos_s01_tickets.ticket_id)`; yields $9.82 across 141 tickets ($1,384.50 gross).
- **Items Per Ticket** = `COUNT(pos_s01_ticket_items.item_id)` / `COUNT(pos_s01_tickets.ticket_id)`; equals 2.37 (334 items across 141 tickets, $1,426.75 total item value).
- **Tender Realization Rate** = `SUM(pos_s01_tenders.amount)` / `SUM(pos_s01_tickets.total)`; evaluates to $1,472.97 tenders across 137 records.
- **Drawer Reconciliation Variance** = `cash_drawer_counts.actual_amount` − `register_reconciliations.expected_amount`; threshold is $0.00 for clean shift sign-off.

## Status Encodings

| Stored value | Meaning | Counts toward shift sales |
| --- | --- | --- |
| `OPEN` | Active register session accepting orders. | Yes |
| `CLOSED` | Completed session pending or finalized with a Z-report. | Yes |
| `RECONCILED` | Balanced drawer count matching register reconciliation logs. | Yes |
| `VOID` | Cancelled line or ticket logged in POS raw audit feeds. | No |

## Reporting Caveats

- Store s01 accumulated 141 tickets but only 137 tender records in `pos_s01_tenders`, reflecting pending or split transaction states.
- All 3 records in `pos_s01_z_reports` cover 2026-08-01; midday sessions on 2026-08-02 remain unreconciled until end-of-day.
- Staffing schedules follow templates between 05:30 and 13:00; time punches and break records track 122 system-wide entries.
- All POS and operational timestamps are recorded in `America/Los_Angeles` local time.