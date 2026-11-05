# Store s02 Shift Handover Reference Note

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | Continuous open drawer period in `register_sessions`, balanced via `cash_drawer_counts`. |
| Z-Report | Final end-of-session audit record in `pos_s02_z_reports` reconciling terminal revenue. |
| Midday Handover | Operational shift change occurring between template blocks `05:30` and `13:00` (`shift_templates`). |
| Cash Variance | Net difference in `int_cash_variances` between counted cash and recorded tenders. |

## 2. Bespoke Metrics & Thresholds

- **Average Ticket Size** = SUM(`pos_s02_tickets.gross_amount`) ÷ COUNT(`pos_s02_tickets.ticket_id`); baseline is $9.90 across 1,384 tickets ($13,706.78 total).
- **Line Item Attach Rate** = COUNT(`pos_s02_ticket_items.item_id`) ÷ COUNT(`pos_s02_tickets.ticket_id`); baseline is 2.30 items/ticket (3,190 items across 1,384 tickets).
- **Average Tender Amount** = SUM(`pos_s02_tenders.amount`) ÷ COUNT(`pos_s02_tenders.tender_id`); baseline is $10.91 across 1,326 transactions ($14,464.87 total).
- **Staffing Coverage Ratio** = COUNT(`time_punches.punch_id`) ÷ COUNT(`shift_assignments.assignment_id`); target is 1.00 (726 punches vs 726 assignments system-wide).

## 3. Status Encodings

| Stored value | Meaning | Counts toward net sales |
| --- | --- | --- |
| `OPEN` | Active terminal session in `register_sessions` accepting tender. | Yes |
| `CLOSED` | Balanced register session reconciled by `cash_drawer_counts` (216 chain records). | Yes |
| `VOID` | Cancelled line or transaction logged in `receipt_voids` (181 chain records). | No |
| `SYNC_ERROR` | Register communication drop recorded in `pos_sync_errors` (5 chain instances). | No |

## 4. Reporting Caveats

- As of simulation timestamp 2026-08-12 15:30:00, table `pos_s02_z_reports` contains 33 closed reports through 2026-08-11; intraday 2026-08-12 data must be queried from unfinalized session tables.
- Total tender value for store s02 ($14,464.87 across 1,326 tenders) exceeds ticket gross revenue ($13,706.78) due to tip line items and multi-tender splits.
- Network anomalies are isolated to 5 chain-wide rows in `pos_sync_errors`; check this table if terminal reconciliation totals do not balance.
- Drawer variance tracking spans 72 unified records in `int_cash_variances`, totaling $-19.00 with an average variance of $-0.26 per counted drawer.