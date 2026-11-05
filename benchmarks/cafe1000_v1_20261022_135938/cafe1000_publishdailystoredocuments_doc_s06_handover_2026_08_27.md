# Store s06 Shift Handover Reference Note

Store s06 operational state through 2026-08-27 15:30:00: 2,163 tickets ($25,430.41 gross), 5,754 ticket items ($26,177.85), 2,091 tenders ($27,102.83), and 52 Z-reports.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | Active POS operating window logged in `register_sessions` (492 enterprise records). |
| Z-Report | Final end-of-day register reconciliation record stored in `pos_s06_z_reports`. |
| Drawer Count | Cash drawer physical audit entry recorded in `cash_drawer_counts` (486 records). |
| Shift Template | Standardized shift configuration spanning 05:30 opening to 13:00 midday turnover. |

## 2. Shift & Register Metrics

- **Average Ticket Value** = SUM(`pos_s06_tickets.gross_amount`) ÷ COUNT(`pos_s06_tickets.ticket_id`); Store s06 lifetime benchmark is $11.76 over 2,163 tickets.
- **Item Attachment Rate** = COUNT(`pos_s06_ticket_items.item_id`) ÷ COUNT(`pos_s06_tickets.ticket_id`); Store s06 runs at 2.66 items per ticket (5,754 items / 2,163 tickets).
- **Average Tender Amount** = SUM(`pos_s06_tenders.amount`) ÷ COUNT(`pos_s06_tenders.tender_id`); Store s06 average is $12.96 across 2,091 transactions.
- **Drawer Balancing Rate** = COUNT(`register_reconciliations.reconciliation_id`) ÷ COUNT(`cash_drawer_counts.count_id`); system baseline is 1.0 (486 reconciliations / 486 drawer counts).

## 3. Session Status Encodings

| Stored value | Meaning | Active Session |
| --- | --- | --- |
| `OPEN` | Terminal actively logging ticket transactions in `register_sessions`. | Yes |
| `CLOSED` | Terminal logged out pending cash drawer drop. | No |
| `RECONCILED` | Session balanced against drawer count in `register_reconciliations`. | No |
| `Z_FILED` | Z-report generated and stored in `pos_s06_z_reports`. | No |

## 4. Reporting Caveats

- Store s06 Z-reports in `pos_s06_z_reports` cover 2026-08-01 through 2026-08-26; the 2026-08-27 business day remains open at the 15:30:00 timestamp.
- System-wide `register_sessions` (492 rows) exceeds `cash_drawer_counts` (486 rows) by exactly 6 in-progress active sessions.
- Midday shift transition occurs at 13:00 according to `shift_templates` (05:30 start to 13:00 midday turnover).
- Total tender gross ($27,102.83 across 2,091 tenders) exceeds ticket gross ($25,430.41 across 2,163 tickets) due to tip line processing.