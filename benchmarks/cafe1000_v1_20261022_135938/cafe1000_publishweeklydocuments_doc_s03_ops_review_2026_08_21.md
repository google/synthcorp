# Store s03 Operations Review - Week Ending 2026-08-21 18:00:00

## Terminology

| Term | Definition |
| --- | --- |
| Daily Throughput | Total receipt volume per calendar day recorded in `receipt_count`. |
| Sales Variance | Percentage change in `net_sales` between consecutive seven-day review cycles. |
| Labor Variance | Difference between scheduled shift hours and punched hours in `labor_daily_summary_by_store`. |
| Equipment Downtime | Out-of-service duration tracked in `ops_mart_equipment_alerts` and `rpt_equipment_uptime_weekly`. |

## Bespoke Metric Formulas & Thresholds

- **Daily Throughput**: Evaluated as `receipt_count` from `weekly_store_sales_summary`; current week totaled 5,299 receipts (prior weeks: 5,124 and 5,137), meeting the operational threshold of ≥ 700 receipts/day.
- **Sales Variance**: Computed as (`net_sales` - LAG(`net_sales`)) / LAG(`net_sales`) from `weekly_store_sales_summary`; grew +8.85% to $66,034.35 (up from $60,665.80 ending 2026-08-14 and $47,685.81 ending 2026-08-07).
- **Effective Tax Yield**: Computed as `tax_collected` / `net_sales`; benchmark is 8.50% ($5,614.02 collected on $66,034.35 for week ending 2026-08-21; $5,157.82 on $60,665.80 ending 2026-08-14).
- **Equipment Reliability**: Calculated as 1 - (downtime hours / operating hours) from `rpt_equipment_uptime_weekly`; minimum acceptable threshold is 98.5%.

## Status Encodings

| Stored value | Meaning | Counts toward review |
| --- | --- | --- |
| `completed` | Fully settled receipt in POS registers; included in `receipt_count`. | Yes |
| `voided` | Canceled before completion; logged in `receipt_voids` (316 system records). | No |
| `refunded` | Post-tender reversal; logged in `refunds` (40 records, $264.00 total). | No |
| `ZREL` | Active loyalty member redemption status in daily operational views. | Yes |

## Reporting Caveats

- Current review cuts off at the simulation state `2026-08-21 17:00:00`; transactions between 17:00:00 and 18:00:00 remain unclosed.
- Dedicated register partition `pos_s03_z_reports` contains 40 rows ending at 2026-08-20; Friday 2026-08-21 register settlement closes during night audit.
- POS ticket item partition `pos_s03_ticket_items` captures 4,075 lines totaling $18,334.65 at an average ticket item value of $4.50.
- All store records and schedules operate strictly under the `America/Los_Angeles` timezone.