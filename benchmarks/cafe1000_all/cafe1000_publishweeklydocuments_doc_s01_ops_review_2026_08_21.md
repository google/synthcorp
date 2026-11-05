# Store s01 Operations Review - Week Ending 2026-08-21 18:00:00

Review evaluating weekly throughput, sales variance, labor hours, and guest satisfaction across Store s01 and network baselines through simulation timestamp 2026-08-21 17:00:00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Throughput | Completed transaction volume recorded in `receipts` or POS feed `pos_s01_tickets`. |
| Net Sales | Revenue excluding tax; aggregated in `weekly_store_sales_summary` (`net_sales`). |
| Tax Collected | Total sales tax collected (`tax_collected`) across eligible register settlements. |
| Labor Hours | Shift hours logged in `sched_time_clock` and consolidated in `int_labor_hours`. |

## 2. Bespoke Metric Formulas & Operational Baselines

- **Store s01 Weekly Net Sales Variance** = (`net_sales` - LAG(`net_sales`)) / LAG(`net_sales`). 
  - Week 2026-08-01 to 2026-08-07: $47,685.81 across 5,137 receipts ($4,056.15 tax).
  - Week 2026-08-08 to 2026-08-14: $60,665.80 across 5,124 receipts ($5,157.82 tax; +27.22%).
  - Week 2026-08-15 to 2026-08-21: $66,034.35 across 5,299 receipts ($5,614.02 tax; +8.85%).
- **Average Store Ticket** = SUM(`net_sales`) / SUM(`receipt_count`). Week ending 2026-08-21 averaged $12.46.
- **Labor Productivity** = SUM(`net_sales`) / SUM(`int_labor_hours.hours`). Minimum network threshold: $60.00/hr.
- **CS Escalation Rate** = COUNT(`cs_escalations`) / COUNT(`cs_tickets`). Evaluated across 487 tickets.

## 3. Status Encodings & System Values

| Stored Value | Meaning | Counts Toward Review |
| --- | --- | --- |
| `completed` | Fulfilled receipt in `fct_receipts` | Yes |
| `receipt_voids` | Cancelled order before register tender (316 rows) | No |
| `refunds` | Processed register returns (40 rows, $264.00 total) | No |
| `refund_requests` | Customer service claims (316 requests, $3,776.00) | No |
| `goodwill_credits` | Support credits issued (316 rows, $3,197.50) | No |

## 4. Reporting Caveats

- `pos_s01_tickets` contains 2,605 records ($28,674.15 gross) covering raw local batches; enterprise metrics must join `receipts` (16,112 rows, $178,032.88).
- `customer_surveys` (24 rows) and `survey_responses` (144 rows) span 2026-08-07 to 2026-08-21; `cs_satisfaction_ratings` contains 0 rows.
- Labor summary table `daily_labor_summary` holds 21 rows spanning 2026-08-01 to 2026-08-21; store-level allocations rely on `labor_daily_summary_by_store` (24 rows).