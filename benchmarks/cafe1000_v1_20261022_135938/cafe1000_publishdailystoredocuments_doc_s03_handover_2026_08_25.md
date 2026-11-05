# Store s03 Shift Handover & Register Operational Reference

Handover log for store s03 covering 1,963 tickets ($22,395.50), 48 POS Z-reports, and register reconciliations through 2026-08-25 15:30:00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | Active terminal login window in `register_sessions`, closed out via `pos_z_reports`. |
| Drawer Count | Physical cash audit recorded in `cash_drawer_counts` at midday and end-of-day. |
| Midday Handover | Transition boundary at 13:00 defined in `shift_templates` (opening 05:30 to 13:00). |
| Tender Audit | Comparison between settled tenders (`pos_s03_tenders`) and ticket sales (`pos_s03_tickets`). |

## 2. Bespoke Metrics

- **Register Balancing Ratio** = SUM(`pos_s03_tenders.amount`) ÷ SUM(`pos_s03_tickets.ticket_total`). Store s03 baseline is 1.06 ($23,736.67 across 1,889 tenders vs. $22,395.50 across 1,963 tickets).
- **Ticket Basket Density** = COUNT(`pos_s03_ticket_items.item_id`) ÷ COUNT(`pos_s03_tickets.ticket_id`). Store s03 standard is 2.59 (5,085 items across 1,963 tickets, averaging $4.53 per item).
- **Drawer Balancing Rate** = COUNT(`register_reconciliations`) ÷ COUNT(`register_sessions`). Network standard is 98.7% (450 completed reconciliations across 456 sessions).
- **Shift Coverage Index** = COUNT(`time_punches`) ÷ COUNT(`shift_assignments`). Must equal 1.00 (1,527 punches against 1,527 scheduled assignments).

## 3. Status Encodings

| Stored value | Meaning | Included in handover reconciliation |
| --- | --- | --- |
| `Z_CLOSED` | Session closed and audited via Z-report (48 store s03 runs). | Yes |
| `OPEN` | Active register session awaiting midday transfer or closeout. | No |
| `RECONCILED` | Cash drawer balanced against terminal receipts in `register_reconciliations`. | Yes |
| `VARIANCE_FLAG` | Cash count discrepancy logged in `int_cash_variances` (-$29.00 network total). | No |

## 4. Reporting Caveats

- Store s03 Z-reports total 48 records covering 2026-08-01 through 2026-08-24; transactions on 2026-08-25 remain in open registers until end-of-day polling.
- Morning shift template spans 05:30 to 13:00; time punches recorded after 13:00 map to the afternoon handover cycle.
- Network-wide, 450 cash drawer counts exist against 456 register sessions, leaving 6 midday open sessions across all 24 registers.
- Store s03 tickets average $11.41, while recorded tenders average $12.57 due to split-tender over-tendering on cash transactions.