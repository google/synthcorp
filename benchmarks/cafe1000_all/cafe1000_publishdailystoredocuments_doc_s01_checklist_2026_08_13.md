# Store s01 Opening and Closing Operations Reference

## Terminology

| Term | Definition |
| --- | --- |
| Register Session | Active POS operational period recorded in `register_sessions` (234 total chain records, 2026-08-01 to 2026-08-13). |
| Z-Report | Final end-of-day register reconciliation record stored in `pos_s01_z_reports` (36 records, 2026-08-01 to 2026-08-12). |
| Cash Drawer Count | Cash settlement audit logged at shift close in `cash_drawer_counts` (234 chain records). |
| Sanitation Check | Food safety and cleaning verification routine logged in `sanitation_checks` (208 total records). |

## Bespoke Metrics & Thresholds

- **Register Cash Variance** = SUM(`cash_drawer_counts.amount`) − SUM(`pos_s01_tenders.amount`); system cash variance baseline stands at -$11.00 across 90 records in `int_cash_variances`.
- **Dial-In Calibration Threshold** = `grinder_calibrations.setting_value`; acceptable calibration range spans 16.0 (minimum) to 38.0 (maximum) across 210 logged adjustments.
- **Store Opening Shift Window** = Earliest shift template start time is `05:30` (`shift_templates.start_time`), with standard morning shift turnover scheduled by `13:00`.
- **Store s01 Average Ticket Value** = SUM(`pos_s01_tickets.gross_sales`) ÷ COUNT(`pos_s01_tickets.ticket_id`), yielding exactly $10.28 ($16,049.92 gross revenue across 1,562 tickets).

## Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 records; completion audit queries must join `pos_s01_z_reports`, `cash_drawer_counts`, and `sanitation_checks` directly instead of task tables.
- Daily food safety logging is incomplete in source data: `view_food_safety_log_summary_2026_08_07` and `view_food_safety_log_summary_2026_08_13` contain 0 rows despite regular operating hours.
- Store s01 tenders (`pos_s01_tenders`: 1,516 rows, $17,162.14) exceed gross ticket items (`pos_s01_ticket_items`: 3,710 rows, $16,516.40) due to gratuity and modifier allocations.
- End-of-day Z-reports for store s01 end on 2026-08-12 (36 rows); records for 2026-08-13 remain unclosed as of simulation timestamp 2026-08-13 15:30:00.