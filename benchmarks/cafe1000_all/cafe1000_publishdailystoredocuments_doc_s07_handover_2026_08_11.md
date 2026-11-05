# Store s07 Shift Handover Reference

Operational state for store s07 at 2026-08-11 15:30:00 America/Los_Angeles: 847 tickets ($8,419.94), 1,962 ticket items ($8,669.55), 821 tenders ($9,011.23), and 20 Z-reports recorded between 2026-08-01 and 2026-08-10.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | Active POS cash drawer window tracked in `register_sessions` and audited by `register_reconciliations`. |
| Z-Report | Final end-of-day terminal batch report in `pos_s07_z_reports` (20 completed batches through 2026-08-10). |
| Midday Handover | Operational shift transition point covered between opening templates (05:30) and afternoon templates (13:00). |
| Cash Variance | Difference between counted tender in `cash_drawer_counts` and system totals in `int_cash_variances`. |

## 2. Bespoke Metrics & Thresholds

- **Average Ticket Value** = SUM(`pos_s07_tickets.gross_revenue`) ÷ COUNT(`pos_s07_tickets.ticket_id`); store s07 baseline is $9.94 across 847 tickets.
- **Basket Attach Rate** = COUNT(`pos_s07_ticket_items.item_id`) ÷ COUNT(`pos_s07_tickets.ticket_id`); s07 threshold is 2.32 items/ticket (1,962 items across 847 tickets).
- **Average Tender Amount** = SUM(`pos_s07_tenders.amount`) ÷ COUNT(`pos_s07_tenders.tender_id`); baseline is $10.98 across 821 tenders.
- **Coverage Punch Ratio** = COUNT(`time_punches.punch_id`) ÷ COUNT(`shift_assignments.assignment_id`); strictly 1.0 (663 punches across 663 scheduled shifts and breaks).

## 3. Register & Session Status Encodings

| Stored value | Meaning | Counts toward shift audit |
| --- | --- | --- |
| `OPEN` | Active register session accepting orders in `register_sessions`. | No |
| `RECONCILED` | Balanced drawer session matched in `register_reconciliations` (198 chain-wide). | Yes |
| `SYNC_ERROR` | Unresolved POS batch upload event from `pos_sync_errors` (3 logged system-wide). | Yes |

## 4. Reporting Caveats

- `pos_s07_z_reports` cover historical closes through 2026-08-10; intraday trading on 2026-08-11 remains in open sessions and is excluded from Z-batches.
- Tenders ($9,011.23) exceed ticket sales ($8,419.94) due to pre-authorizations and tip disbursements logged in `tip_pools`.
- Shift templates span 05:30 to 13:00; time punches outside this range require exception clearance before pay period close on 2026-08-17.
- Cash variance audits in `int_cash_variances` average $-0.37 per event ($-20.00 total across 54 records); store s07 must log uncounted drawers immediately.