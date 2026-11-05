# Store s01 Operations Review - Week Ending 2026-08-14 18:00:00

## Terminology

| Term | Definition |
| --- | --- |
| Net Sales | Revenue excluding tax collected, aggregating `receipts` or `weekly_store_sales_summary`. |
| Throughput | Total completed customer transactions measured via `receipt_count`. |
| Sales Variance | Difference in net sales between prior week (W/E 2026-08-07) and current week (W/E 2026-08-14). |
| Labor Hours | Recorded employee shift duration sourced from `time_punches` and `int_labor_hours`. |

## Metrics and Formulas

- **Sales Variance ($)** = Current `net_sales` ($60,665.80) − Prior `net_sales` ($47,685.81) = +$12,979.99 lift (+27.22%).
- **Weekly Throughput Variance** = Current `receipt_count` (5,124) − Prior `receipt_count` (5,137) = -13 receipts (-0.25%).
- **Average Spend per Receipt** = `net_sales` ÷ `receipt_count`. Increased from $9.28 (prior week) to $11.84 (current week).
- **Tax Rate Realization** = `tax_collected` ÷ `net_sales`. Evaluated at 8.50% ($5,157.82 on $60,665.80 current; $4,056.15 on $47,685.81 prior).
- **POS Ticket Item Average** = SUM(`pos_s01_ticket_items.amount`) ÷ COUNT(`pos_s01_tickets`), tracking store s01 benchmark ticket size ($10.33 average ticket across 1,682 raw POS tickets).

## Encodings and Statuses

| Stored value | Meaning | Included in Store s01 Ops |
| --- | --- | --- |
| `s01` | Store identifier for flagship operations | Yes |
| `America/Los_Angeles` | Local store timezone across all operational events | Yes |
| `pos_s01_tickets` | Raw store register ticket entries (1,682 records, $17,376.10) | Yes |
| `pos_s01_tenders` | Register settlements for store s01 (1,632 records, $18,583.87) | Yes |
| `pos_s01_z_reports` | Store daily end-of-day reconciliation summaries (39 records) | Yes |

## Reporting Caveats

- Simulation snapshot cut off at 2026-08-14 17:00:00; review period captures operations through week ending 2026-08-14.
- Guest satisfaction surveys (`customer_surveys`: 16 rows, `survey_responses`: 96 rows) span 2026-08-07 to 2026-08-14 across all stores; `view_survey_recipients_and_rate_2026_08_14` contains 0 rows.
- Labor summary table `daily_labor_summary` contains 14 rows total (2026-08-01 to 2026-08-14); labor hours must join on store-specific punch logs (`sched_time_clock`).