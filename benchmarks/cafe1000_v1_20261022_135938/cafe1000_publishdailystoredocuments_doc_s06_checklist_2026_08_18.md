# Store s06 Opening and Closing Checklist

## 1. Terminology

| Term | Definition |
| --- | --- |
| Z-Report | End-of-day register settlement record in `pos_s06_z_reports`; 34 reports recorded between 2026-08-01 and 2026-08-17. |
| Register Settlement | Daily drawer reconciliation balancing `cash_drawer_counts` against `register_reconciliations` (324 network records). |
| Sanitation Check | Food safety and operational hygiene routine recorded in `sanitation_checks` (288 network records). |
| Grinder Dial-In | Equipment calibration verified at opening in `grinder_calibrations`; valid setting values range from 15.0 to 38.0. |

## 2. Bespoke Metrics & Thresholds

- **POS Ticket Average** = SUM(`pos_s06_tickets.gross_amount`) ÷ COUNT(`pos_s06_tickets.id`); baseline is $10.72 across 1,436 tickets ($15,393.13 total).
- **Tender-to-Ticket Net** = SUM(`pos_s06_tenders.amount`) − SUM(`pos_s06_tickets.gross_amount`); reads 1,386 tender lines ($16,342.74 total) against 1,436 tickets.
- **Item Attach Rate** = COUNT(`pos_s06_ticket_items.id`) ÷ COUNT(`pos_s06_tickets.id`); reads 3,512 item rows ($15,848.55 total) across 1,436 tickets (2.45 items/ticket).
- **Cash Drawer Variance** = SUM(`int_cash_variances.gross_amount`) ÷ COUNT(`int_cash_variances.id`); network average is $-0.12 across 180 records ($-21.00 total).

## 3. Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 rows despite 12 `store_task_templates`; checklists must be evaluated via `sanitation_checks` (288 rows), `temperature_readings` (1,152 rows), and `grinder_calibrations` (290 rows).
- `pos_s06_z_reports` coverage ends on 2026-08-17 (34 records); end-of-day settlement for 2026-08-18 is unposted as of the 2026-08-18 15:30:00 timestamp.
- Store opening shifts begin at 05:30 and closing handovers align to 13:00 per `shift_templates` (9 templates).
- Daily cash variance reporting in `rpt_cash_variance_daily` reports $0.00 across 88 records, which contradicts the $-21.00 variance captured in `int_cash_variances`.