# Store s01 Shift Handover Reference

Handover baseline for store s01 as of simulation timestamp 2026-08-21 15:30:00 (`America/Los_Angeles`).

## Terminology

| Term | Definition |
| --- | --- |
| Register Session | Continuous terminal run in `register_sessions` (378 enterprise sessions, 2026-08-01 to 2026-08-21). |
| Z-Report | POS end-of-day reconciliation; Store s01 has 60 closed runs in `pos_s01_z_reports` through 2026-08-20. |
| Midday Cutover | Shift rotation window between morning template `05:30` and midday template `13:00` from `shift_templates`. |
| Food Safety Check | Midday operational check; 2 completed logs for 2026-08-21 in `view_food_safety_log_summary_2026_08_21`. |

## Metrics and Formulas

- **Store s01 Ticket Average** = SUM(`amount`) ÷ COUNT(`ticket_id`) from `pos_s01_tickets`; evaluates to $11.01 across 2,605 tickets ($28,674.15 gross).
- **Store s01 Item Attach Rate** = COUNT(`item_id`) ÷ COUNT(`ticket_id`) from `pos_s01_ticket_items` and `pos_s01_tickets`; evaluates to 2.50 items/ticket (6,522 items, $29,536.30 gross).
- **Store s01 Tender Value** = SUM(`amount`) ÷ COUNT(`tender_id`) from `pos_s01_tenders`; evaluates to $12.10 across 2,526 tenders ($30,554.56 gross).
- **Drawer Variance Rate** = SUM(`variance_amount`) ÷ COUNT(`variance_id`) from `int_cash_variances`; benchmark is -$0.08 across 234 logged events (-$18.00 gross).

## Reporting Caveats

- `pos_s01_z_reports` covers completed dates up to 2026-08-20 (60 records); the 2026-08-21 midday session remains open at the 15:30:00 timestamp.
- POS terminal fleet across stores totals 18 units in `pos_terminal_configs` and `registers`; 10 error events are logged in `pos_sync_errors`.
- Staffing records track 1,295 rows each in `shift_assignments`, `time_punches`, and `break_records` across the 2026-08-01 to 2026-08-21 window.
- All store trading, shift templates (9 templates, 05:30 to 13:00), and cash timestamps resolve to `America/Los_Angeles`.