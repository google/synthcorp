# Store s07 Shift Handover Reference

Operational state for Store s07 as of 2026-08-24 15:30:00 (`America/Los_Angeles`).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | Active POS terminal operating window logged in `register_sessions` (438 sessions chain-wide). |
| Z-Report | Final end-of-shift register batch balancing record logged in `pos_s07_z_reports` (46 records). |
| Cash Drawer Count | Physical midday or end-of-day currency tally recorded in `cash_drawer_counts` (432 rows). |
| Coverage Shift | Staff roster block mapped between `shift_assignments` (1,476 rows) and `time_punches`. |

## 2. Bespoke Metrics

- **Store Ticket Average** = SUM(`pos_s07_tickets.gross_amount`) ÷ COUNT(`pos_s07_tickets.ticket_id`); Store s07 lifetime baseline is $11.23 ($21,705.62 across 1,933 tickets).
- **Store Line Attach Rate** = COUNT(`pos_s07_ticket_items.item_id`) ÷ COUNT(`pos_s07_tickets.ticket_id`); s07 standard is 2.54 items per ticket (4,909 items totaling $22,327.50).
- **Store Tender Average** = SUM(`pos_s07_tenders.amount`) ÷ COUNT(`pos_s07_tenders.tender_id`); s07 baseline is $12.40 across 1,863 transactions ($23,095.32 gross).
- **Drawer Cash Variance** = SUM(`int_cash_variances.variance_amount`); network cumulative variance is -$37.00 across 288 evaluated drawer counts (average -$0.13).

## 3. Register and Session Encodings

| Stored value | Meaning | Counts toward net sales |
| --- | --- | --- |
| `CLOSED` | Register session terminated and posted to `pos_s07_z_reports` (46 sessions). | Yes |
| `RECONCILED` | Drawer count verified in `register_reconciliations` (432 chain rows). | Yes |
| `SYNC_ERROR` | Terminal communication discrepancy captured in `pos_sync_errors` (11 rows). | No |

## 4. Reporting Caveats

- Midday handover queries on 2026-08-24 reflect open active sessions; `pos_s07_z_reports` only contains finalized days through 2026-08-23.
- Across the chain, 432 `register_reconciliations` and `cash_drawer_counts` exist against 438 `register_sessions`, leaving 6 sessions active before end-of-day count.
- Staff shift scheduling operates within `shift_templates` spanning opening at 05:30 through changeover at 13:00.
- POS sync failures must be excluded using `pos_sync_errors` (11 occurrences) when reconciling s07 ticket totals.