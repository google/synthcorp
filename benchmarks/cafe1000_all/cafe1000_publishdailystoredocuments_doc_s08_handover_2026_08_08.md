# Store s08 Shift Handover Reference Note

## Terminology

| Term | Definition |
| --- | --- |
| Register Session | Operational terminal window in `register_sessions` tied to drawer counts and pos reconciliation. |
| Z-Report | Final end-of-day register settlement batch recorded in `pos_s08_z_reports`. |
| Shift Assignment | Scheduled work allocation in `shift_assignments` mapped to templates spanning 05:30 to 13:00. |
| Tender Record | Payment transaction line logged in `pos_s08_tenders` against closed tickets. |

## Metrics

- **Average Ticket** = SUM(`pos_s08_tickets.gross_amount`) ÷ COUNT(`pos_s08_tickets.ticket_id`); store s08 benchmark is $9.07 ($5,687.95 across 627 tickets).
- **Items Per Ticket** = COUNT(`pos_s08_ticket_items.item_id`) ÷ COUNT(`pos_s08_tickets.ticket_id`); midday baseline is 2.17 (1,363 items over 627 tickets).
- **Tender Realization Ratio** = SUM(`pos_s08_tenders.amount`) ÷ SUM(`pos_s08_tickets.gross_amount`); store s08 level is 1.06 ($6,040.56 tenders across 605 rows vs. $5,687.95 ticket gross).
- **Drawer Discrepancy** = `cash_drawer_counts.actual_amount` − `cash_drawer_counts.expected_amount`; threshold is ±$0.00 across 144 chain reconciliation events.

## Status Encodings

| Stored value | Meaning | Counts toward register sales |
| --- | --- | --- |
| `OPEN` | Active register session receiving midday orders. | Yes |
| `CLOSED` | Balanced session finalized with completed cash count. | Yes |
| `VOID` | Cancelled order line logged in `pos_voids_raw` (101 chain rows). | No |
| `ZREL` | Zero-balance loyalty release state flagged in member ledger. | No |

## Reporting Caveats

- Store s08 operates in `America/Los_Angeles`; date rollups must truncate local timestamps rather than converting to UTC.
- `pos_s08_z_reports` contains 14 completed batch runs from 2026-08-01 through 2026-08-07; midday handover at 2026-08-08 15:30:00 precedes day-end Z-reporting.
- Store s08 ticket count (627) exceeds tender rows (605) by 22 transactions representing active open tabs or uncollected walkouts.
- Roster coverage joins `shift_assignments` (477 rows) directly to `time_punches` (477 rows); unassigned floor assistance punches lack a template link.