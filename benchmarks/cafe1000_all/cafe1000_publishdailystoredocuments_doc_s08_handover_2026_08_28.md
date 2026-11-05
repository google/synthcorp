# Store s08 Shift Handover Reference

Simulation cutoff: 2026-08-28 15:30:00. Data reflects Store s08 POS metrics, terminal sessions, and staffing logs.

## Terminology

| Term | Definition |
| --- | --- |
| Register Session | Active terminal drawer window in `register_sessions` balanced via `cash_drawer_counts`. |
| Z-Report | Final end-of-day register settlement record; Store s08 logged 54 records through 2026-08-27 in `pos_s08_z_reports`. |
| Midday Handover | Transition logged at 15:30:00 between morning templates (05:30) and evening shifts. |
| Drawer Reconciliation | Matching POS session cash against recorded physically pulled counts in `register_reconciliations`. |

## Bespoke Metrics & Thresholds

- **Store s08 Average Ticket** = SUM(`pos_s08_tickets.gross_revenue`) ÷ COUNT(`pos_s08_tickets.ticket_id`); Store s08 benchmark is $11.42 across 2,356 tickets ($26,916.60 cumulative gross).
- **Store s08 Item Attach Rate** = COUNT(`pos_s08_ticket_items.item_id`) ÷ COUNT(`pos_s08_tickets.ticket_id`); stands at 2.60 items per ticket (6,117 items divided by 2,356 tickets).
- **Tender Variance Ratio** = SUM(`pos_s08_tenders.amount`) − SUM(`pos_s08_tickets.gross_revenue`); Store s08 tender records total $28,695.27 across 2,276 lines vs $26,916.60 in ticket value (delta +$1,778.67 due to tip allocation).
- **Staffing Break Ratio** = COUNT(`break_records.break_id`) ÷ COUNT(`time_punches.punch_id`); threshold is exactly 1.0 (1,682 punches to 1,682 break records across 1,682 shift assignments).

## Status Encodings

| Stored value | Meaning | Counts in shift audit |
| --- | --- | --- |
| `RECONCILED` | Complete drawer reconciliation balancing POS to physical count (504 system-wide rows). | Yes |
| `ZREL` | Active loyalty member transaction state tracked in `view_member_zrel_count_2026_08_28`. | Yes |
| `SYNC_ERR` | POS hardware synchronization failure; 13 network events stored in `pos_sync_errors`. | No |
| `VOID` | Voided transaction item line; tracked in `receipt_voids` (414 rows system-wide). | No |

## Reporting Caveats

- Midday handover queries run at 15:30:00; Store s08 sessions for 2026-08-28 remain open and unbatched in `pos_s08_z_reports` (latest Z-report is 2026-08-27).
- Shift start templates range from 05:30 to 13:00; afternoon roster punches overlap midday handovers.
- Tender row counts (2,276) do not match raw ticket counts (2,356) due to split-tender and uncollected counter receipts.
- POS sync failures (`pos_sync_errors`, 13 rows) omit terminal session lines until offline queues drain.