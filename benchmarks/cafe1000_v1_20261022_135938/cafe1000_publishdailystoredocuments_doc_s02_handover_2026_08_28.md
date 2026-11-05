# Store s02 Shift Handover Reference Note

## Terminology

| Term | Definition |
| --- | --- |
| Register Session | POS drawer assignment period recorded in `register_sessions`. |
| Z-Report | End-of-day register closure record in `pos_s02_z_reports` (81 rows through 2026-08-27). |
| Midday Handover | Shift transition window at the 13:00 schedule cut defined in `shift_templates`. |
| Drawer Count | Physical cash count entered into `cash_drawer_counts`. |

## Metrics & Thresholds

- **Cash Variance** = SUM(`counted_cash` - `expected_cash`) from `register_reconciliations`; tolerance threshold is ±$5.00 per drawer session.
- **Store s02 Average Ticket** = SUM(`amount`) ÷ COUNT(`ticket_id`) from `pos_s02_tickets` (historical baseline: $11.63 across 3,462 tickets).
- **Item-to-Ticket Ratio** = COUNT(`ticket_item_id`) ÷ COUNT(`ticket_id`) from `pos_s02_ticket_items` and `pos_s02_tickets` (s02 baseline: 2.63 items per ticket across 9,118 items).
- **Coverage Ratio** = COUNT(`punch_id`) ÷ COUNT(`shift_id`) from `time_punches` and `shift_assignments` (1,682 records scheduled).

## Status Encodings

| Stored Value | Meaning | Counts Toward Sales |
| --- | --- | --- |
| `OPEN` | Active drawer session currently processing receipts | Yes |
| `CLOSED` | Completed session awaiting drawer count balancing | Yes |
| `RECONCILED` | Reconciled against `cash_drawer_counts` and balanced | Yes |
| `VOIDED` | Cancelled transaction; tracked via `int_voids_and_comps` | No |

## Reporting Caveats

- As of simulation timestamp `2026-08-28 15:30:00`, Store s02 z-reports in `pos_s02_z_reports` cover up to `2026-08-27` (81 records); midday `2026-08-28` register sessions remain open.
- Store s02 gross tickets total $40,246.48 (3,462 tickets), while tender records total $42,735.91 (3,345 rows in `pos_s02_tenders`); do not enforce 1:1 ticket-to-tender cardinality.
- All store schedules and punch events operate in `America/Los_Angeles` timezone with morning openings at 05:30 and handover at 13:00 (`shift_templates`).
- POS communication interruptions across registers are logged in `pos_sync_errors` (13 errors system-wide).