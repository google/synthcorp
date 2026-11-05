# Store s02 Shift Handover Reference

Operational handover reference for Store s02 as of 2026-08-15 15:30:00, covering register sessions, staffing punches, and midday drawer balancing.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Midday Handover | Operational rotation between morning (05:30) and midday (13:00) shift template windows. |
| Register Session | Active POS drawer cycle bounded by `cash_drawer_counts` and `register_reconciliations`. |
| Z-Report | Final register reconciliation report (`pos_s02_z_reports`), totaling 42 runs for Store s02. |
| Cash Variance | Discrepancy between expected POS totals and drawer counts recorded in `int_cash_variances`. |

## 2. Shift Metrics & Thresholds

- **Store s02 Average Ticket** = SUM(`pos_s02_tickets.amount`) ÷ COUNT(`pos_s02_tickets.ticket_id`); baseline is $10.21 across 1,757 tickets ($17,944.55 total).
- **Items Per Ticket** = COUNT(`pos_s02_ticket_items.item_id`) ÷ COUNT(`pos_s02_tickets.ticket_id`); Store s02 tracks 4,131 items totaling $18,502.75 ($4.48 average item).
- **Store s02 Tender Realization** = SUM(`pos_s02_tenders.amount`); settled at $18,967.70 across 1,686 tender records ($11.25 average tender).
- **Cash Variance Tolerance** = Drawer alert flag if ABS(`int_cash_variances.variance_amount`) > $0.00; network benchmark is -$0.12 across 126 audited records.

## 3. Session and Register Status Encodings

| Stored Value | Meaning | Counts Toward Active Labor/POS |
| --- | --- | --- |
| `OPEN` | Register currently accepting orders; active session. | Yes |
| `RECONCILED` | Balanced drawer closed via `register_reconciliations` (270 network total). | No |
| `SUSPENDED` | Paused session during mandatory break (`break_records`, 905 rows). | No |
| `SYNC_ERROR` | Terminal communication failure; 7 unassigned events in `pos_sync_errors`. | No |

## 4. Reporting Caveats

- Simulation snapshot is 2026-08-15 15:30:00; morning-to-midday templates (05:30 to 13:00) are fully completed, but PM shifts are active.
- Store s02 Z-reports cover 2026-08-01 through 2026-08-14 (42 reports); August 15 Z-reports post at evening terminal shutdown.
- POS tender count (1,686) is lower than ticket count (1,757) due to voids and comps tracked in `int_voids_and_comps` (48 rows).
- Chain-wide `register_sessions`, `cash_drawer_counts`, and `register_reconciliations` maintain an exact 1:1:1 audit count of 270 rows.