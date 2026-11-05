# Store s07 Opening and Closing Operational Checklist

## Terminology

| Term | Definition |
| --- | --- |
| Z-Report | POS end-of-day register settlement record in `pos_s07_z_reports` (44 records from 2026-08-01 to 2026-08-22). |
| Cash Drawer Count | Physical cash verification recorded in `cash_drawer_counts` (414 system rows from 2026-08-01 to 2026-08-23). |
| Register Reconciliation | Balancing drawer tenders against sales in `register_reconciliations` (414 system rows). |
| Sanitation Check | Food contact surface and station sanitization verification logged in `sanitation_checks` (368 network rows). |

## Bespoke Metrics & Thresholds

- **Store s07 Ticket Average** = SUM(`pos_s07_tickets.gross_amount`) / COUNT(`pos_s07_tickets.ticket_id`); Store s07 produced 1,855 tickets totaling $20,582.75 (average $11.10).
- **POS Item Sales** = COUNT(`pos_s07_ticket_items.item_id`); Store s07 logged 4,665 items totaling $21,173.55 (average $4.54).
- **Tender Settlement Total** = SUM(`pos_s07_tenders.amount`); Store s07 settled 1,788 tenders totaling $21,889.08 (average $12.24).
- **Dial-in Calibration Range** = Setting value in `grinder_calibrations`; valid operating bounds are 15.0 to 38.0 across 370 recorded events.
- **Cash Drawer Variance** = `actual_amount` − `expected_amount` in `int_cash_variances`; tracked across 270 records totaling $-34.00 (average $-0.13).

## Reporting Caveats

- Operational checklist tables `store_tasks` and `store_task_completions` have 0 rows; checklist verification depends on `pos_s07_z_reports`, `cash_drawer_counts`, and `sanitation_checks`.
- Store s07 operates in time zone `America/Los_Angeles` with opening and closing shifts scheduled between 05:30 and 13:00 via 9 `shift_templates`.
- Daily food safety logs in `view_food_safety_log_summary` had 0 logs recorded on 2026-08-07, 2026-08-13, 2026-08-15, 2026-08-20, and 2026-08-23.
- Register reconciliation data for Store s07 spans 2026-08-01 through 2026-08-22 across 44 Z-reports; 2026-08-23 closing settlements are unposted as of simulation timestamp 2026-08-23 15:30:00.