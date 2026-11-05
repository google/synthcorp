# Store s05 Operations Review - Week Ending 2026-08-07 18:00:00

## Terminology

| Term | Definition |
| --- | --- |
| Throughput | Completed customer orders recorded as rows in `pos_s05_tickets`. |
| Sales Variance | Difference between actual net ticket amounts and planned targets in `daily_sales_summary`. |
| Productive Labor | Clocked shift duration from `sched_time_clock` less break time in `sched_breaks`. |
| Survey CSAT | Guest response score logged in `survey_responses` associated with `customer_surveys`. |

## Bespoke Metrics & Thresholds

- **Throughput Rate**: COUNT(`pos_s05_tickets.ticket_id`) = 514 tickets across the period; minimum weekly operating threshold is 500 tickets.
- **Store Net Sales**: SUM(`pos_s05_tickets.amount`) = $4,711.37 (network total: $47,685.81 net sales across 5,137 receipts plus $4,056.15 tax collected).
- **Basket Intensity**: COUNT(`pos_s05_ticket_items.item_id`) ÷ COUNT(`pos_s05_tickets.ticket_id`) = 1,137 ÷ 514 (2.21 items/ticket); target threshold is ≥ 2.10.
- **Labor Efficiency**: Net sales divided by hours in `daily_labor_summary`; benchmark threshold is ≥ $85.00/hour.

## Status Encodings

| Stored value | Meaning | Counts toward review |
| --- | --- | --- |
| `CLOSED` | Completed register run in `pos_s05_z_reports` (12 batches, 2026-08-01 to 2026-08-06). | Yes |
| `SETTLED` | Processed payment record in `pos_s05_tenders` (497 records, $5,010.89). | Yes |
| `VOID` | Cancelled order line logged in `receipt_voids` (106 network rows). | No |
| `REFUND` | Customer payout reversed in `refunds` (8 network rows, $24.00 total). | No |

## Reporting Caveats

- `pos_s05_z_reports` contains 12 sessions covering 2026-08-01 through 2026-08-06; unbatched registers for 2026-08-07 remain pending closeout as of 17:00:00 simulation time.
- Tender collections in `pos_s05_tenders` ($5,010.89 across 497 tenders) exceed net ticket value ($4,711.37) due to tip pool additions and sales tax.
- Guest satisfaction records in `survey_responses` (48 rows) and `customer_surveys` (8 rows) post on 2026-08-07; store attribution requires filtering by matching receipt keys.
- Weekly inventory reconciliation in `weekly_inventory_variance` operates on an 8-store aggregation batch posted on 2026-08-07.