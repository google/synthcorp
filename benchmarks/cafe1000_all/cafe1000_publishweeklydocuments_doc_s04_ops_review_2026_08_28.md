# Store s04 Operations Review - Week Ending 2026-08-28 18:00:00

## Terminology

| Term | Definition |
| --- | --- |
| Daily Throughput | Total completed customer transactions logged in `receipt_count` or `pos_s04_tickets`. |
| Net Sales | Revenue excluding tax from `net_sales` (recorded in `daily_sales_summary`). |
| Sanitation Check | Food safety shift compliance logged in `sanitation_checks` and `temperature_readings`. |
| Labor Hours | Shift durations derived from `time_punches` and reported in `daily_labor_summary`. |

## Metric Formulas and Thresholds

- **Daily Throughput**: `receipt_count` / 7 operating days; current week totaled 5,044 receipts (averaging 720.57/day).
- **Sales Variance**: (`net_sales` - LAG(`net_sales`)) / LAG(`net_sales`); current week ($71,201.08) grew +7.82% over prior week ($66,034.35).
- **Food Safety Compliance**: COUNT(`temperature_readings`) meeting regulatory limits; store s04 had 0 active critical violations.
- **Labor Productivity**: `net_sales` / SUM(`hours_worked` in `int_labor_hours`); target threshold is >= $70.00/hr.

## Status Encodings

| Stored Value | Meaning | Counts Toward Report |
| --- | --- | --- |
| `ZREL` | Loyalty earn/burn receipt status in daily audit views | Yes |
| `CLOSED` | Completed register shift session in `pos_s04_z_reports` | Yes |
| `OPEN` | Active register session in `register_sessions` | No |
| `VOID` | Cancelled ticket line item in `receipt_voids` | No |

## Reporting Caveats

- Week ending 2026-08-28 metrics reflect 5,044 receipts and $71,201.08 net sales cut off at simulation time 2026-08-28 17:00:00.
- POS store table `pos_s04_z_reports` contains 54 records covering 2026-08-01 through 2026-08-27; the 2026-08-28 report generates after 18:00:00.
- Tax collections ($6,053.13) are recorded in `tax_collected` and excluded from `net_sales` calculations.
- Net sales trended upward across all 4 tracked periods: $47,685.81 (W1), $60,665.80 (W2), $66,034.35 (W3), and $71,201.08 (W4).