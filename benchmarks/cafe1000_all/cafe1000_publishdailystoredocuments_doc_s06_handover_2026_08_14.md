# Store s06 Shift Handover Reference Note

Operational metrics and register controls for Store s06 as of 2026-08-14 15:30:00 (America/Los_Angeles).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | Continuous terminal operating window logged in `register_sessions` (252 total chain sessions). |
| Z-Report | Final end-of-day register balancing record stored in `pos_s06_z_reports` (26 runs through 2026-08-13). |
| Drawer Reconciliation | Cash drawer count audit tracked in `cash_drawer_counts` and `register_reconciliations`. |
| Shift Assignment | Scheduled partner coverage row in `shift_assignments` mapping to `shift_templates`. |

## 2. Bespoke Metrics & Thresholds

- **Average Ticket Value** = SUM(`pos_s06_tickets.gross_revenue`) ÷ COUNT(`pos_s06_tickets.ticket_id`). Store s06 benchmark is $10.53 ($11,235.44 across 1,067 tickets).
- **Basket Line Depth** = COUNT(`pos_s06_ticket_items.item_id`) ÷ COUNT(`pos_s06_tickets.ticket_id`). Store s06 average is 2.42 items per ticket (2,581 items across 1,067 tickets at $4.48 average).
- **Tender Variance Ratio** = SUM(`pos_s06_tenders.tender_amount`) − SUM(`pos_s06_tickets.gross_revenue`). Store s06 variance total is $677.29 ($11,912.73 tenders vs. $11,235.44 tickets across 1,032 tenders).
- **Scheduled Opening Coverage** = Template start bound read from `shift_templates.start_time` (05:30 early shift to 13:00 midday turnover).

## 3. Status Encodings

| Stored value | Meaning | Counts toward sales |
| --- | --- | --- |
| `OPEN` | Active register session accepting orders | No |
| `CLOSED` | Balanced session finalized with Z-report | Yes |
| `RECONCILED` | Cash drawer matches recorded tender lines | Yes |
| `VARIANCE_FLAG` | Cash drawer discrepancy exceeding tolerance | Yes |

## 4. Reporting Caveats

- End-of-day Z-reports for store s06 cover 2026-08-01 through 2026-08-13 (26 records); the 2026-08-14 midday handover remains unreconciled until close.
- Raw ticket items (`pos_s06_ticket_items`) sum to $11,575.50 gross, exceeding net ticket headers ($11,235.44) due to discounts and modifier adjustments.
- Shift assignments span templates between 05:30 and 13:00; mid-afternoon records at 15:30:00 require cross-referencing active punches in `time_punches`.