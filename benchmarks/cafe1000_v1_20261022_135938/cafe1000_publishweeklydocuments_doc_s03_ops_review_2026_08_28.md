# Store s03 Operations Review - Week Ending 2026-08-28 18:00:00

## Terminology

| Term | Definition |
| --- | --- |
| Throughput | Total completed customer transactions evaluated by `receipt_count`. |
| Net Sales | Revenue excluding tax collected, read from `net_sales`. |
| Tax Collected | Total sales tax remitted at POS, read from `tax_collected`. |
| Register Session | Shift drawer cycle recorded in `pos_s03_z_reports` (54 total logged sessions). |

## Bespoke Metric Formulas and Thresholds

- **Daily Throughput**: `receipt_count` / 7; reads `receipt_count`. Store s03 averaged 720.57 receipts/day for the week ending 2026-08-28 (5,044 receipts total).
- **Sales Variance**: (`net_sales` - prior `net_sales`) / prior `net_sales`; reads `net_sales`. Net sales grew +7.82% week-over-week ($71,201.08 vs $66,034.35).
- **Tax Collection Ratio**: `tax_collected` / `net_sales`; reads `tax_collected` and `net_sales`. Evaluates to 8.50% ($6,053.13 on $71,201.08).
- **Work Order Incident Rate**: COUNT(`maintenance_work_orders`) / COUNT(`equipment`); reads 3 rows in `maintenance_work_orders` against 120 total fleet rows in `equipment`.

## Status Code and Category Encodings

| Stored value | Meaning | Counts toward net sales |
| --- | --- | --- |
| `ZREL` | Zero-value promotional loyalty drink redemption voucher. | No |

## Reporting Caveats

- Simulation database state is timestamped at 2026-08-28 17:00:00, one hour prior to the weekly review close (2026-08-28 18:00:00).
- Direct POS terminal extraction logs 2,202 raw tickets ($25,911.57 gross) in `pos_s03_tickets`, whereas weekly summary tables capture 5,044 receipts ($71,201.08).
- Store s03 four-week historical net sales grew consecutively: $47,685.81 (Aug 01–07), $60,665.80 (Aug 08–14), $66,034.35 (Aug 15–21), and $71,201.08 (Aug 22–28).
- Reliability reporting is backed by 36 records in `rpt_equipment_uptime_weekly` and 32 records in `ops_mart_equipment_alerts`.