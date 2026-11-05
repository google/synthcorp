# Store s03 Shift Handover Reference Note

As of 2026-08-17 15:30:00, Store s03 registers record 1,290 cumulative tickets ($13,673.31 gross, $10.60 average ticket), 3,147 ticket items ($14,098.00 gross), and 1,243 tenders ($14,542.28 gross) across 32 completed Z-reports.

## Terminology

| Term | Definition |
| --- | --- |
| Register Session | Active terminal session mapped across chain `register_sessions` (306 total rows). |
| Z-Report | End-of-day terminal balancing record in `pos_s03_z_reports` (32 completed rows). |
| Midday Handover | Operational shift change between morning (05:30) and afternoon (13:00) templates. |
| Drawer Variance | Difference between `cash_drawer_counts` and `register_reconciliations` (306 rows each). |

## Bespoke Metric Formulas & Thresholds

- **Average Ticket Value** = SUM(`pos_s03_tickets.gross_amount`) ÷ COUNT(`pos_s03_tickets.ticket_id`); s03 baseline is $10.60.
- **Item Attach Rate** = COUNT(`pos_s03_ticket_items.item_id`) ÷ COUNT(`pos_s03_tickets.ticket_id`); s03 standard is 2.44 items/ticket (3,147 items across 1,290 tickets).
- **Tender Variance Ratio** = SUM(`pos_s03_tenders.amount`) ÷ SUM(`pos_s03_tickets.gross_amount`); store s03 ratio is 1.063 ($14,542.28 tenders vs $13,673.31 tickets).
- **Staffing Punch Ratio** = COUNT(`time_punches.punch_id`) ÷ COUNT(`shift_assignments.assignment_id`); network threshold is exactly 1.00 (1,044 punches across 1,044 assignments).

## Status Encodings

| Stored value | Meaning | Counts |
| --- | --- | --- |
| `05:30` | Earliest template shift start time (`shift_templates`). | Yes |
| `13:00` | Latest template shift start time (`shift_templates`). | Yes |
| `ZREL` | Active loyalty redemption member status (`view_member_zrel_count_2026_08_17`). | Yes |

## Reporting Caveats

- `pos_s03_z_reports` contains 32 reports covering 2026-08-01 through 2026-08-16; midday 2026-08-17 terminal sessions remain open until close.
- Cumulative tenders ($14,542.28 across 1,243 records) exceed ticket sales ($13,673.31 across 1,290 records) due to over-tenders and tip adjustments.
- Midday food safety verification logs 2 completed records for 2026-08-17 in `view_food_safety_log_summary_2026_08_17`.
- Shift assignments and time punches match exactly at 1,044 rows across the network through 2026-08-17.