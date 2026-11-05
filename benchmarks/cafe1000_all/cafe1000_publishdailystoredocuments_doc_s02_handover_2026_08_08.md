# Store s02 Shift Handover Reference Note

## Terminology

| Term | Definition |
| --- | --- |
| Register Session | Active terminal operating window logged in `register_sessions` (144 total records network-wide). |
| Z-Report | Final register end-of-day reconciliation report stored in `pos_s02_z_reports` (21 records). |
| Shift Template | Predefined scheduling block from `shift_templates` spanning 05:30 opening to 13:00 afternoon shift. |
| Drawer Reconciliation | Session-end cash comparison between `cash_drawer_counts` and `register_reconciliations`. |

## Metric Formulas and Thresholds

- **Average Ticket Amount** = SUM(`pos_s02_tickets.amount`) / COUNT(`pos_s02_tickets.ticket_id`); Store s02 baseline is $8.84 across 877 tickets ($7,751.89 total).
- **Items Per Ticket** = COUNT(`pos_s02_ticket_items.item_id`) / COUNT(`pos_s02_tickets.ticket_id`); Store s02 benchmark is 2.11 (1,855 items against 877 tickets).
- **Tender Variance Ratio** = (SUM(`pos_s02_tenders.amount`) - SUM(`pos_s02_tickets.amount`)) / SUM(`pos_s02_tickets.amount`); s02 tenders sum to $8,206.87 across 842 records.
- **Tip Pool Allocation** = SUM(`tip_pools.amount`) / COUNT(`shift_assignments.assignment_id`); network average is $154.67 across 64 tip pools ($9,898.78 total).

## Status Encodings

| Stored value | Meaning | Counts toward shift totals |
| --- | --- | --- |
| `OPEN` | Active register session currently processing sales. | No |
| `CLOSED` | Session ended by cashier; pending terminal reconciliation. | Yes |
| `RECONCILED` | Session cash counted and verified in `register_reconciliations`. | Yes |
| `VOID` | Voided transaction logged in `pos_voids_raw` or cancelled session. | No |

## Reporting Caveats

- Operating timestamps use `America/Los_Angeles`; midday handover transitions occur between the 05:30 opening shift template and 13:00 changeover.
- `pos_s02_z_reports` contains 21 reports through 2026-08-07; midday handover on 2026-08-08 precedes end-of-day Z-report generation.
- Store s02 ticket metrics capture 877 tickets ($7,751.89) and 842 tenders up to the simulation timestamp of 2026-08-08 15:30:00.
- Tip pool records in `tip_pools` cover 64 completed distributions and exclude unassigned `time_punches` (477 total records).