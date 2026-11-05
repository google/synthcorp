# Store s01 Shift Handover Reference

Operational state for Store s01 as of 2026-08-13 15:30:00 (America/Los_Angeles).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | POS terminal operational period recorded in `register_sessions` tied to a terminal ID. |
| Midday Handover | Operational shift change between morning (05:30) and afternoon (13:00) templates. |
| Z-Report | Final end-of-day register closure record in `pos_s01_z_reports` reconciling tendered totals. |
| Cash Reconciliation | Balance check recorded in `register_reconciliations` against physical `cash_drawer_counts`. |

## 2. Metrics

- **Average Ticket (s01)** = SUM(`pos_s01_tickets.gross_amount`) ÷ COUNT(`pos_s01_tickets.ticket_id`); baseline is $10.28 across 1,562 tickets ($16,049.92 total).
- **Line Item Average** = SUM(`pos_s01_ticket_items.amount`) ÷ COUNT(`pos_s01_ticket_items.item_id`); baseline is $4.45 across 3,710 records ($16,516.40 total).
- **Tendered Average** = SUM(`pos_s01_tenders.amount`) ÷ COUNT(`pos_s01_tenders.tender_id`); baseline is $11.32 across 1,516 payments ($17,162.14 total).
- **Scheduled Coverage** = COUNT(`time_punches.punch_id`) ÷ COUNT(`shift_assignments.assignment_id`); equals 1.0 (791 actual punches against 791 assignments, with 791 logged break records).

## 3. Status encodings

| Stored value | Meaning | Counts toward sales |
| --- | --- | --- |
| `OPEN` | Active register session processing transactions. | Yes |
| `CLOSED` | Completed session pending drawer count reconciliation. | Yes |
| `RECONCILED` | Terminal drawer count confirmed with zero unverified variance. | Yes |
| `VOID` | Cancelled line or order logged before payment capture. | No |

## 4. Reporting caveats

- `pos_s01_z_reports` contains 36 batches covering 2026-08-01 through 2026-08-12; active sessions on 2026-08-13 post Z-reports at evening store close.
- Tenders (`pos_s01_tenders`: 1,516 rows) count below tickets (`pos_s01_tickets`: 1,562 rows) due to zero-total promotional checks and split tender configurations.
- Store shift templates define core operational handovers at 05:30 and 13:00; time punch queries must match timezone `America/Los_Angeles`.
- Systemwide `register_sessions`, `cash_drawer_counts`, and `register_reconciliations` each maintain exactly 234 records across all 18 network registers.