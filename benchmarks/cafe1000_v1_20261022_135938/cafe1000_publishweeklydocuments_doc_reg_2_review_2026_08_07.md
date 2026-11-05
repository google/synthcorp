# Region 2 Weekly Performance Review - Week Ending 2026-08-07 18:00:00

## Terminology

| Term | Definition |
| --- | --- |
| Daily Sales Pack | Daily sales record in `franchise_daily_sales_reports` (72 rows across 12 franchisees, 2026-08-01 to 2026-08-06). |
| POS Batch | Closed register report in `pos_z_reports` (103 batches, $41,938.16 total) tied to `register_sessions` (126 rows). |
| Labor Schedule Shift | Scheduled work window in `shift_assignments` matched against punch records in `time_punches` (417 rows each). |
| Food Safety Log | Sanitation check record in `sanitation_checks` (112 rows) verifying daily store opening and mid-day health standards. |

## Bespoke Metric Formulas and Thresholds

- **Store Sales Pacing**: SUM(`receipts.amount`) evaluated against store forecast; corporate baseline across all 20 stores totals $48,729.75 over 5,320 receipts (average ticket $9.16).
- **Franchise Daily Revenue Pacing**: SUM(`franchise_daily_sales_reports.gross_sales`); Region franchisees f01–f12 logged $4,096.00 across 72 daily reports (average ticket $56.89).
- **District Labor Target Variance**: (SUM(`time_punches.hours_worked`) − SUM(`shift_assignments.scheduled_hours`)) ÷ SUM(`shift_assignments.scheduled_hours`), evaluated across 417 punches.
- **Audit Compliance Rate**: COUNT(`sanitation_checks.check_id`) ÷ expected checks (14 per store per week); stores s01–s08 logged 112 checks (100% pacing).

## Status Encodings

| Stored value | Meaning | Counts toward review |
| --- | --- | --- |
| `America/Los_Angeles` | Store operational timezone in `stores` and `sched_locations` (20 stores). | Yes |
| `CLOSED` | Balanced session state in `register_sessions` (126 sessions) and `pos_z_reports`. | Yes |
| `VOID` | Voided register line in `receipt_voids` (106 rows) and `pos_voids_raw` (85 rows). | No |
| `REFUND` | Reversal entry in `refunds` (8 rows, $24.00 total) and `refund_requests` (98 rows). | No |

## Reporting Caveats

- Both `store_audits` and `franchise_audits` contain 0 rows; audit compliance must be queried from `sanitation_checks` and `view_weekly_franchise_compliance_2026_08_07` (72 rows).
- Franchise daily sales tables (`fr_f01_daily_sales` through `fr_f12_daily_sales`) only span 2026-08-01 through 2026-08-06 (6 rows each); 2026-08-07 summaries close after 18:00:00.
- `view_food_safety_log_summary_2026_08_07` reports 0 rows at 17:00:00 simulation cutoff; logs from 2026-08-01 through 2026-08-06 contain 1 to 3 daily entries.
- POS terminal ticketing is split between corporate store feeds (`pos_s01_*` to `pos_s08_*`) and consolidated tables (`pos_tickets_raw`, 4,309 rows).