# Store s04 Shift Handover Reference Note

Simulation timestamp: 2026-08-19 15:30:00. Store s04 cumulative POS activity: 1,506 tickets ($16,227.48 gross), 3,714 ticket items ($16,715.20 gross), and 1,437 tenders ($17,127.43 gross).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | Active cashier drawer cycle in `register_sessions`, balanced via `cash_drawer_counts`. |
| Z-Report | Terminal end-of-day register report in `pos_s04_z_reports` (36 rows, 2026-08-01 to 2026-08-18). |
| Shift Template | Standard scheduled coverage block in `shift_templates` spanning 05:30 opening to 13:00 midday handover. |
| Midday Handover | Operational exchange at 13:00 transitioning drawer custodianship and break relief. |

## 2. Bespoke Metrics & Thresholds

- **Average Ticket Value** = SUM(`pos_s04_tickets.gross_amount`) ÷ COUNT(`pos_s04_tickets.ticket_id`); baseline is $10.78 across 1,506 tickets.
- **Item Attach Rate** = COUNT(`pos_s04_ticket_items.item_id`) ÷ COUNT(`pos_s04_tickets.ticket_id`); Store s04 baseline is 2.47 items per ticket (3,714 items ÷ 1,506 tickets).
- **Tender Variance Ratio** = SUM(`pos_s04_tenders.amount`) ÷ SUM(`pos_s04_tickets.gross_amount`); reads 1.055 ($17,127.43 tenders vs $16,227.48 tickets).
- **Drawer Discrepancy** = `cash_drawer_counts.closing_amount` − `cash_drawer_counts.opening_amount`; evaluated against `register_reconciliations` at session end.

## 3. Status Encodings

| Stored Value | Meaning | Counts Toward Shift Sales |
| --- | --- | --- |
| `OPEN` | Active register session accepting tenders | Yes |
| `CLOSED` | Register session locked for count verification | Yes |
| `RECONCILED` | Reconciled against tender journal in `register_reconciliations` | Yes |
| `VOID` | Canceled transaction recorded in `receipt_voids` | No |

## 4. Reporting Caveats

- Z-reports in `pos_s04_z_reports` cover up to 2026-08-18 (36 reports); current day (2026-08-19) registers remain in live `register_sessions`.
- System-wide staffing tables reflect 1,164 `shift_assignments`, 1,164 `time_punches`, and 1,164 `break_records`; unscheduled floor coverage does not write automatic punch records.
- Midday operational shift (05:30 to 13:00) concluded prior to current simulation time (15:30:00); afternoon shift is actively open.
- POS terminal configurations total 18 across 26 company and franchise stores; Store s04 mapping uses dedicated configurations in `pos_terminal_configs`.