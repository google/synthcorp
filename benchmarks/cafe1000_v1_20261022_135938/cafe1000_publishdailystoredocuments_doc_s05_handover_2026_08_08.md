# Store s05 Shift Handover Reference Note

## Terminology

| Term | Definition |
| --- | --- |
| Register Session | Active drawer period recorded in `register_sessions` paired to `cash_drawer_counts`. |
| Midday Handover | Staffing and till transition between shift template `05:30` and shift template `13:00`. |
| Z-Report | Final end-of-day register report recorded in `pos_s05_z_reports` (14 stored rows). |
| Drawer Reconciliation | Verified cash audit logged in `register_reconciliations` (144 total system rows). |

## Metric Formulas and Thresholds

- **Average Ticket Gross** = SUM(`pos_s05_tickets.amount`) ÷ COUNT(`pos_s05_tickets.ticket_id`). Store s05 benchmark is $9.14 across 598 tickets ($5,464.88 gross amount).
- **Basket Unit Depth** = COUNT(`pos_s05_ticket_items.item_id`) ÷ COUNT(`pos_s05_tickets.ticket_id`). Store s05 benchmark is 2.20 items per ticket (1,314 items ÷ 598 tickets).
- **Tender Collection Variance** = SUM(`pos_s05_tenders.amount`) − SUM(`pos_s05_tickets.amount`). Store s05 tenders total $5,802.39 across 576 rows vs. $5,464.88 ticket gross.
- **Coverage Punch Ratio** = COUNT(`time_punches.punch_id`) ÷ COUNT(`shift_assignments.assignment_id`). Network threshold is 1.00 (477 punches to 477 assignments).

## Status Encodings

| Stored Value | Meaning | Counts in Shift Sales |
| --- | --- | --- |
| `OPEN` | Active drawer session currently processing POS tenders | Yes |
| `CLOSED` | Shift drawer closed pending physical cash count | Yes |
| `RECONCILED` | Terminal audit verified in `register_reconciliations` | Yes |
| `ZREL` | End-of-day Z-report released for export batch ingestion | No |

## Reporting Caveats

- At simulation timestamp 2026-08-08 15:30:00, midday trade is active; `pos_s05_z_reports` covers only completed days from 2026-08-01 through 2026-08-07.
- Store s05 ticket count (598) exceeds tender count (576) while tender dollars ($5,802.39) exceed ticket gross ($5,464.88) due to split payments and tip tenders.
- Shift handover scheduling is anchored to `shift_templates` spanning 05:30 to 13:00; break records match time punches exactly at 477 rows.
- Network register tables (`register_sessions`, `cash_drawer_counts`, `register_reconciliations`) contain exactly 144 rows each across 18 active registers.