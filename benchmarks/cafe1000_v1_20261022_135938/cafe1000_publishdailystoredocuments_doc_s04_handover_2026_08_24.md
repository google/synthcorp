# Store s04 Shift Handover Reference Note

## Terminology

| Term | Definition |
| --- | --- |
| Midday Handover | Shift transition logged up to simulation timestamp 2026-08-24 15:30:00. |
| Register Session | Active POS terminal operating window logged in `register_sessions` (438 rows chain-wide). |
| Z-Report | Terminal closeout batch; store s04 contains 46 rows in `pos_s04_z_reports` (2026-08-01 to 2026-08-23). |
| Shift Assignment | Scheduled work allocation recorded in `shift_assignments` (1,476 rows chain-wide). |

## Bespoke Metrics & Thresholds

- **Store s04 Gross Ticket Sales** = SUM(`pos_s04_tickets.total_amount`); totals $21,710.52 across 1,925 tickets (average ticket $11.28).
- **Store s04 Tendered Sales** = SUM(`pos_s04_tenders.amount`); totals $22,972.19 across 1,845 tender transactions (average $12.45).
- **Store s04 Line Item Revenue** = SUM(`pos_s04_ticket_items.amount`); totals $22,363.80 across 4,945 items (average $4.52).
- **Shift Break Coverage Rate** = COUNT(`break_records`) ÷ COUNT(`time_punches`); strictly 1,476 breaks to 1,476 punches (1.00 ratio).

## Shift & Session Status Encodings

| Stored value | Meaning | Counts |
| --- | --- | --- |
| `05:30` | Earliest morning shift template start in `shift_templates`. | Yes |
| `13:00` | Latest midday shift template start in `shift_templates`. | Yes |
| `America/Los_Angeles` | Store s04 operating timezone logged in `stores` and `sched_locations`. | Yes |

## Reporting Caveats

- `pos_s04_z_reports` covers 46 reconciled runs up to 2026-08-23; the active midday session on 2026-08-24 has not posted a Z-report.
- Store s04 has 1,925 ticket records in `pos_s04_tickets` against 1,845 tender records in `pos_s04_tenders`.
- Across all 24 registers, `register_reconciliations` has 432 rows versus 438 rows in `register_sessions`, reflecting 6 unreconciled sessions chain-wide.
- Schedule tables record 1,404 rows in `sched_shifts` and `sched_time_clock`, whereas HR logs record 1,476 rows in `shift_assignments` and `time_punches`.