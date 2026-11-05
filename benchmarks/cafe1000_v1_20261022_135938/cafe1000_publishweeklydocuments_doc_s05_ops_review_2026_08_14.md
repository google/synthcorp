# Store s05 Operations Review - Week Ending 2026-08-14 18:00:00

## Terminology

| Term | Definition |
| --- | --- |
| Daily Throughput | Completed customer orders recorded per day in `receipts` or `pos_s05_tickets`. |
| Sales Variance | Week-over-week net sales change tracked in `weekly_store_sales_summary`. |
| Labor Hours | Recorded employee shift durations from `int_labor_hours` and `time_punches`. |
| Guest Satisfaction | Evaluation scores captured across `customer_surveys` and `survey_responses`. |

## Bespoke Metric Formulas and Thresholds

- **Net Sales Variance** = (`net_sales` - prior `net_sales`) ÷ prior `net_sales`. Week ending 2026-08-14 reached $60,665.80 vs $47,685.81 prior week (+27.22%).
- **Throughput Ticket Average** = SUM(`net_sales`) ÷ SUM(`receipt_count`). Current week averaged $11.84 across 5,124 receipts vs $9.28 across 5,137 prior week receipts.
- **Store s05 POS Ticket Average** = SUM(`pos_s05_tickets.gross_sales`) ÷ COUNT(`pos_s05_tickets.ticket_id`). Totalled $11,107.79 across 1,077 tickets ($10.31 average).
- **Effective Sales Tax Rate** = SUM(`tax_collected`) ÷ SUM(`net_sales`). Week ending 2026-08-14 yielded $5,157.82 (8.50%) vs prior week $4,056.15 (8.51%).

## Status Encodings

| Stored Value | Meaning | Counts |
| --- | --- | --- |
| `ZREL` | Zero-price promotional reward or member release in `view_member_zrel_count_2026_08_14`. | No |
| `COMPLETED` | Fully settled receipt row in `receipts` (10,627 rows system-wide). | Yes |
| `VOID` | Cancelled order or transaction in `receipt_voids` (210 rows) and `pos_voids_raw`. | No |
| `REFUND` | Settled transaction reversal in `refunds` (24 rows, $104.00 total). | No |

## Reporting Caveats

- At simulation timestamp 2026-08-14 17:00:00, operations for the final hour leading up to 18:00:00 are unfinalized.
- `pos_s05_tickets` covers 1,077 tickets and 26 `pos_s05_z_reports` extending only through 2026-08-13.
- Aggregate labor table `int_labor_hours` lists 40 rows and 2,481.50 hours through 2026-08-13, excluding active 2026-08-14 punches.
- Survey view `view_survey_recipients_and_rate_2026_08_14` contains 0 rows; satisfaction metrics rely on 96 total `survey_responses`.