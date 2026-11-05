# Store s07 Opening and Closing Checklist Reference

Operational checklist reference for Store s07 covering morning opening routines, register drawer settlement, and daily sanitation execution.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Opening Checklist | Operational readiness verification executed prior to the earliest shift template start at 05:30. |
| Z-Report | Terminal end-of-day register balancing record; Store s07 maintains 46 rows in `pos_s07_z_reports`. |
| Register Session | Active register operational window; tracked network-wide across 438 rows in `register_sessions`. |
| Sanitation Check | Food contact surface, line hygiene, and temperature inspection logged in `sanitation_checks` (384 network rows). |

## 2. Metrics

- **Store s07 Tender Capture Rate** = SUM(`pos_s07_tenders.amount`) ÷ SUM(`pos_s07_tickets.total_amount`). Store s07 accumulated $23,095.32 across 1,863 tender records against $21,705.62 across 1,933 tickets.
- **Store s07 Basket Item Density** = COUNT(`pos_s07_ticket_items.item_id`) ÷ COUNT(`pos_s07_tickets.ticket_id`). Store s07 processed 4,909 items over 1,933 tickets (average ticket $11.23; average item price $4.55).
- **Register Drawer Cash Variance** = `cash_drawer_counts.actual_amount` − `cash_drawer_counts.expected_amount`. Network table `int_cash_variances` holds 288 rows totaling -$37.00.
- **Card Settlement Velocity** = COUNT(`card_settlements.settlement_id`) ÷ operating days. Network card settlements total 192 transactions and $4,696.21 (average $24.46) from 2026-08-01 to 2026-08-24.

## 3. Reporting Caveats

- Tables `store_tasks` and `store_task_completions` contain 0 rows; checklist audit queries must join directly to `sanitation_checks` (384 rows) and `pos_s07_z_reports` (46 rows).
- Store s07 POS activity and Z-reports cover 2026-08-01 through 2026-08-23; queries for 2026-08-24 return zero records for this store.
- Store s07 operating records are localized to `America/Los_Angeles`; shift templates run 05:30 to 13:00 local time and require conversion when joining UTC-stamped system logs.
- Tender gross ($23,095.32) exceeds ticket gross ($21,705.62) due to captured tips and tender-level processing surcharges.