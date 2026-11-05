# Store s04 Shift Handover Reference

## Terminology

| Term | Definition |
| --- | --- |
| Register Session | Terminal operating period recorded in `register_sessions` (456 records chain-wide). |
| Z-Report | Daily terminal batch settlement logged in `pos_s04_z_reports` (48 rows through 2026-08-24). |
| Midday Handover | Operational custody transfer occurring at simulation timestamp 2026-08-25 15:30:00. |
| Drawer Reconciliation | Variance balance between counted cash in `cash_drawer_counts` and `register_reconciliations` (450 rows each). |

## Metrics and Thresholds

- **Ticket Average Gross** = SUM(`pos_s04_tickets.gross_amount`) ÷ COUNT(`pos_s04_tickets.ticket_id`); cumulative store baseline is $11.32 across 1,999 tickets ($22,629.96 gross).
- **Item Average Gross** = SUM(`pos_s04_ticket_items.item_amount`) ÷ COUNT(`pos_s04_ticket_items.item_id`); cumulative store baseline is $4.53 across 5,150 ticket items ($23,305.30 gross).
- **Tender Average Ticket** = SUM(`pos_s04_tenders.tender_amount`) ÷ COUNT(`pos_s04_tenders.tender_id`); cumulative store baseline is $12.50 across 1,914 tenders ($23,928.44 gross).
- **Shift Template Span** = `shift_templates.end_time` (13:00) − `shift_templates.start_time` (05:30); evaluated against 1,527 `time_punches`.

## Status Encodings

| Stored value | Meaning | Counts toward net sales |
| --- | --- | --- |
| `ZREL` | Released loyalty ledger adjustment transaction | No |

## Reporting Caveats

- Store s04 Z-reports run from 2026-08-01 through 2026-08-24 (`pos_s04_z_reports` has 48 rows); midday shift handover at 2026-08-25 15:30:00 occurs mid-session before daily Z-close.
- Across all locations, `register_sessions` (456 rows) exceeds `register_reconciliations` (450 rows) by 6 active, unclosed sessions.
- Store staffing schedules map to `America/Los_Angeles` across 1,527 `shift_assignments` and 1,527 `time_punches`.
- Chain-wide sales refunds represent 48 transactions totaling $352.00 ($7.33 average amount); Store s04 tickets do not net refunds automatically within raw tender tables.