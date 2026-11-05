# Store s06 Opening and Closing Checklist

## Terminology

| Term | Definition |
| --- | --- |
| Z-Report | Final end-of-day register settlement balancing tender and revenue, stored in `pos_s06_z_reports` (30 rows). |
| Drawer Count | Opening float and end-of-day physical cash audit logged in `cash_drawer_counts` (288 network rows). |
| Grinder Dial-In | Mandatory morning espresso calibration recorded in `grinder_calibrations` (setting range 16.0 to 38.0). |
| Sanitation Check | Daily facility hygiene and line check logged in `sanitation_checks` (256 network rows). |

## Metric Formulas and Operational Thresholds

- **Daily Ticket Volume**: COUNT(`ticket_id`) from `pos_s06_tickets`. Baseline across 2026-08-01 to 2026-08-15 is 1,256 tickets with gross revenue of $13,257.68 (average ticket $10.56).
- **Tender Variance**: SUM(`pos_s06_tenders.amount`) − SUM(`pos_s06_tickets.total_amount`). Store s06 tenders totaled $14,077.25 across 1,213 records against $13,257.68 ticket revenue.
- **Cash Reconciliation Variance**: `actual_cash_amount` − `expected_cash_amount` from `cash_drawer_counts` joined with `register_reconciliations`. Expected variance is $0.00 (`int_cash_variances` tracked -$6.00 across 144 network rows).
- **Item Sales per Ticket**: COUNT(`pos_s06_ticket_items.item_id`) ÷ COUNT(`pos_s06_tickets.ticket_id`). Store s06 threshold benchmark is 2.42 items/ticket (3,038 items totaling $13,659.15, averaging $4.50 per item).

## Reporting Caveats

- Dedicated completion tables `store_tasks`, `store_task_completions`, and `ops_mart_task_compliance` contain 0 rows; task verification queries must join operational logs (`pos_s06_z_reports`, `sanitation_checks`, and `temperature_readings`).
- `pos_s06_z_reports` contains exactly 30 entries between 2026-08-01 and 2026-08-15, representing exactly two register reconciliations per operating day.
- Operational schedules evaluate in timezone `America/Los_Angeles`; opening shifts commence at 05:30 and closing shifts terminate after 13:00 per `shift_templates`.
- Equipment monitoring relies on network IoT captures; equipment-level failures do not prevent checklist sign-off in the absence of rows in `corrective_actions`.