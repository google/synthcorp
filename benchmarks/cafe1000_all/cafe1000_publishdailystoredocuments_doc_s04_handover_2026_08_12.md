# Store s04 Shift Handover Reference Note

Simulation snapshot as of 2026-08-12 15:30:00. Store s04 registers: 946 tickets ($9,674.91 gross), 2,242 ticket items ($9,953.75), 897 tenders ($10,179.84), and 22 Z-reports across the 2026-08-01 to 2026-08-11 operational window.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | Active POS cashier session mapped across 216 chain rows in `register_sessions`. |
| Z-Report | Final daily register closure report recorded in `pos_s04_z_reports` (22 rows). |
| Midday Handover | Shift rotation between opening template (`05:30`) and afternoon template (`13:00`). |
| Drawer Reconciliation | Verified physical cash count logged in `cash_drawer_counts` and `register_reconciliations` (216 rows each). |

## 2. Bespoke Metrics

- **Store Average Ticket** = SUM(`pos_s04_tickets.gross_revenue`) ÷ COUNT(`pos_s04_tickets`). Benchmark: $10.23 over 946 tickets.
- **Store Item Average** = SUM(`pos_s04_ticket_items.gross_amount`) ÷ COUNT(`pos_s04_ticket_items`). Benchmark: $4.44 across 2,242 lines.
- **Average Tender Amount** = SUM(`pos_s04_tenders.gross_amount`) ÷ COUNT(`pos_s04_tenders`). Benchmark: $11.35 over 897 tenders.
- **Staffing Coverage Ratio** = COUNT(`time_punches`) ÷ COUNT(`shift_assignments`). Parity ratio is 1.0 (726 punches to 726 assignments, with 726 `break_records`).

## 3. Status Encodings

| Stored value | Meaning | Counts |
| --- | --- | --- |
| `America/Los_Angeles` | Store operating timezone in `dim_store` and `sched_locations`. | Yes |
| `05:30` | Earliest morning shift template start in `shift_templates`. | Yes |
| `13:00` | Standard midday shift template start in `shift_templates`. | Yes |
| `5` | Unresolved POS transmission errors logged in `pos_sync_errors`. | No |

## 4. Reporting Caveats

- Store s04 operational POS tables (`pos_s04_tickets`, `pos_s04_tenders`, `pos_s04_z_reports`) cover 2026-08-01 through 2026-08-11; 2026-08-12 data remains in flight.
- Tables `hourly_traffic_s04_wk1` through `hourly_traffic_s04_wk4` contain 0 rows; midday traffic queries must use `int_hourly_store_sales` (75 rows).
- 5 POS transmission faults logged in `pos_sync_errors` are omitted from tender calculations.
- Register drawer counts and reconciliations match 1:1 chain-wide with 216 records each through 2026-08-12.