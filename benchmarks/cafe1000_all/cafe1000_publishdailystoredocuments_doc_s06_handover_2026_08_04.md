# Store s06 Shift Handover Reference

Simulation state through 2026-08-04 15:30:00 (America/Los_Angeles). Covers POS terminal performance, drawer reconciliations, and midday staffing handovers for store s06.

## Terminology

| Term | Definition |
| --- | --- |
| Register Session | Active POS shift assignment tied to drawer counts in `register_sessions`. |
| Z-Report | Final end-of-day register reconciliation logged in `pos_s06_z_reports`. |
| Handover Interval | Midday coverage switch between shift templates (05:30 open to 13:00 transition). |
| Drawer Audit | Physical cash count recorded in `cash_drawer_counts` prior to session close. |

## Bespoke Metrics & Thresholds

- **Average Ticket Value** = SUM(`pos_s06_tickets.gross_amount`) ÷ COUNT(`pos_s06_tickets.ticket_id`); Store s06 baseline is $8.59 across 245 tickets ($2,104.96 gross).
- **Unit Attachment Rate** = COUNT(`pos_s06_ticket_items.item_id`) ÷ COUNT(`pos_s06_tickets.ticket_id`); s06 benchmark is 2.09 items/ticket (513 items, $2,184.75 gross).
- **Tender Variance** = SUM(`pos_s06_tenders.tender_amount`) - SUM(`pos_s06_tickets.gross_amount`); s06 recorded $2,215.31 tender across 232 tender rows.
- **Drawer Balancing Threshold** = ABS(`cash_drawer_counts.cash_actual` - `cash_drawer_counts.cash_expected`); must equal $0.00 to pass without escalation in `register_reconciliations`.

## Status Codes and Encodings

| Stored value | Meaning | Counts toward sales |
| --- | --- | --- |
| `OPEN` | Active register session currently processing live receipts. | Yes |
| `CLOSED` | Shift ended; cash drawer pulled for handover counting. | Yes |
| `RECONCILED` | Cash drawer count matches system total in `register_reconciliations`. | Yes |
| `DISCREPANT` | Unbalanced cash drawer count flagged during reconciliation. | No |

## Reporting Caveats

- `pos_s06_z_reports` contains 6 archived records covering 2026-08-01 through 2026-08-03; 2026-08-04 midday sessions remain open until daily close.
- Scheduled staffing draws from `shift_templates` spanning 05:30 to 13:00; break compliance is recorded directly in `sched_breaks`.
- Ticket revenue ($2,104.96) diverges from item gross ($2,184.75) due to promotional offsets and discounts.
- Register session metrics reflect store s06 terminal activity; company-wide totals reflect 18 registers and 72 reconciliations.