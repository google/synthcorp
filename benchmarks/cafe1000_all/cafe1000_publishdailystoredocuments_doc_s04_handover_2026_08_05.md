# Store s04 Shift Handover Reference Note

Simulation timestamp: 2026-08-05 15:30:00. Store s04 midday handover covering register sessions, staffing coverage, and register reconciliations across 2026-08-01 through 2026-08-05.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Midday Handover | Operational transition window executed at 15:30:00 dividing morning and evening labor coverage. |
| Register Session | One `register_sessions` record tied to a physical POS terminal and specific cashier shift assignment. |
| Drawer Reconciliation | Cash variance check logged in `register_reconciliations` comparing `cash_drawer_counts` to logged tenders. |
| Z-Report | Final end-of-day register batch settlement logged in `pos_s04_z_reports` (`pos_z_reports`). |

## 2. Bespoke Metric Formulas & Operational Targets

- **Store s04 Average Ticket** = SUM(`pos_s04_tickets.total_amount`) / COUNT(`pos_s04_tickets.ticket_id`); baseline is $9.82 across 329 tickets ($3,231.25 gross).
- **POS Tender Capture Rate** = SUM(`pos_s04_tenders.amount`) / SUM(`pos_s04_tickets.total_amount`); current total is $3,414.25 across 310 tenders.
- **Item Multiplier (Attach Rate)** = COUNT(`pos_s04_ticket_items.item_id`) / COUNT(`pos_s04_tickets.ticket_id`); sits at 2.33 items/ticket (768 items totaling $3,321.50).
- **Scheduled Time Clock Adherence** = COUNT(`sched_time_clock.id`) / COUNT(`sched_shifts.id`); benchmark is 100% (240 clocked events to 240 shifts).

## 3. Register & Shift Status Encodings

| Stored value | Meaning | Counts toward active floor coverage |
| --- | --- | --- |
| `OPEN` | Active register session accepting pos_s04_tenders | Yes |
| `RECONCILED` | Balanced register session verified via register_reconciliations | No |
| `ON_BREAK` | Employee logged in break_records / sched_breaks (240 logged) | No |
| `CLOSED` | Finalized session closed prior to pos_s04_z_reports | No |

## 4. Reporting Caveats

- `pos_s04_z_reports` contains 8 closed reports covering 2026-08-01 to 2026-08-04; midday 2026-08-05 sessions remain open in `register_sessions` until store close.
- Network-wide register totals show 90 `register_sessions`, 90 `cash_drawer_counts`, and 90 `register_reconciliations` spanning 18 physical terminals.
- Shift timing defaults to templates spanning 05:30 to 13:00; midday relief clocks in between 13:00 and 15:30:00 across 294 total shift assignments.
- Online dispatch integrations (`dd_orders` = 264, `ue_orders` = 264) inject digital delivery tickets directly to POS logs without manual cashier entry.