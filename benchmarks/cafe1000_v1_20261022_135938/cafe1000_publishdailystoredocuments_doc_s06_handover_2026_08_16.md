# Store s06 Shift Handover Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | Active POS terminal assignment period logged in `register_sessions`. |
| Z-Report | End-of-day register closure summary stored in `pos_s06_z_reports` (30 runs through 2026-08-15). |
| Cash Drawer Count | Currency reconciliation audit recorded in `cash_drawer_counts` against `register_reconciliations`. |
| Midday Handover | Operational shift interval defined across `shift_templates` (05:30 start to 13:00 transition). |

## 2. Metric Formulas and Thresholds

- **Average Ticket Amount** = SUM(`pos_s06_tickets.gross_amount`) ÷ COUNT(`pos_s06_tickets.ticket_id`); Store s06 baseline is $10.56 ($13,257.68 across 1,256 tickets).
- **Item Attach Rate** = COUNT(`pos_s06_ticket_items.item_id`) ÷ COUNT(`pos_s06_tickets.ticket_id`); Store s06 baseline is 2.42 items/ticket (3,038 items, $13,659.15 gross, $4.50 average).
- **Tender Volume Yield** = SUM(`pos_s06_tenders.amount`) ÷ COUNT(`pos_s06_tenders.tender_id`); Store s06 averages $11.61 per tender across 1,213 records ($14,077.25 total).
- **Cash Drawer Variance** = ABS(`cash_drawer_counts.counted_amount` − `register_reconciliations.expected_amount`); net variance benchmark is $-6.00 across 144 audits in `int_cash_variances`.

## 3. Status Encodings

| Stored value | Meaning | Counts toward sales |
| --- | --- | --- |
| `completed` | Settled transaction fulfilled at counter; 1,256 records in `pos_s06_tickets`. | Yes |
| `voided` | Cancelled order before tender completion; 240 records in `receipt_voids`. | No |
| `refunded` | Post-sale transaction reversal; 32 records ($168.00 total) in `refunds`. | No |
| `sync_error` | POS synchronization failure; 7 network records logged in `pos_sync_errors`. | No |

## 4. Reporting Caveats

- Finalized Z-reports (`pos_s06_z_reports`) cover 2026-08-01 through 2026-08-15; midday shifts on 2026-08-16 remain unfinalized in `register_sessions` at simulation timestamp 2026-08-16 15:30:00.
- Staffing shifts follow 05:30–13:00 templates; midday shift balance requires 1:1 record alignment across `shift_assignments` (975 rows), `time_punches` (975 rows), and `break_records` (975 rows).
- Gross tender sum ($14,077.25) exceeds ticket gross sales ($13,257.68) due to tip pool collections ($20,606.35 across 128 pools in `tip_pools`) and multi-tender line splits.
- Network register analysis must strictly filter by terminal; exactly 18 registers operate across stores, accounting for 288 total sessions in `register_sessions` (16 sessions per device).