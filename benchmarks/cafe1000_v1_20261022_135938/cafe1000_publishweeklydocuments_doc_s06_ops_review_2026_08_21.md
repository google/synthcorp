# Store s06 Operations Review - Week Ending 2026-08-21 18:00:00

## Terminology

| Term | Definition |
| --- | --- |
| Net Sales | Total settled register sales from `net_sales`, excluding `tax_collected`. |
| Daily Throughput | Finalized transactions per operating day derived from `receipt_count`. |
| Walk-in Monitoring | Equipment temperature verification in `temperature_readings` (target 33°F–40°F). |
| Labor Hours | Worked shift hours captured in `time_punches` and summarized in `int_labor_hours`. |

## Metric Formulas and Thresholds

- **Sales Variance** = (`net_sales` - LAG(`net_sales`)) / LAG(`net_sales`). Week ending 2026-08-21 reached $66,034.35 (+8.85% vs prior week $60,665.80; +38.48% vs week ending 2026-08-07 at $47,685.81).
- **Daily Throughput** = `receipt_count` / 7 operating days. Averaged 757.0 receipts/day (5,299 receipts) for week ending 2026-08-21, up from 732.0 (5,124) and 733.9 (5,137).
- **Walk-in Refrigeration Excursions** = COUNT(*) WHERE `temperature_readings` > 40°F. Exactly 0 excursions recorded (`temperature_excursions` = 0 rows across 1,345 system readings).
- **Labor Productivity** = `net_sales` / SUM(`int_labor_hours`). Evaluated weekly using `daily_labor_summary` and `rpt_labor_productivity_weekly`.

## Status and Category Encodings

| Stored value | Meaning | Counts toward net sales |
| --- | --- | --- |
| `completed` | Ticket finalized and settled via `receipt_payments`. | Yes |
| `voided` | Cancelled order recorded in `receipt_voids` (316 total system rows). | No |
| `refunded` | Reversal recorded in `refunds` (40 rows, $264.00 total across chain). | No |

## Reporting Caveats

- Operating logs end at simulation timestamp 2026-08-21 17:00:00; transactions between 17:00:00 and the nominal review window (18:00:00) remain unfinalized.
- Stored POS table `pos_s06_tickets` contains 1,692 records ($18,671.20 gross) and reflects store register raw exports through 2026-08-20, excluding omnibus weekly rollup summaries.
- `pos_s06_z_reports` contains 40 batches covering 2026-08-01 through 2026-08-20; day 2026-08-21 relies on flash session data.
- Tax amounts ($5,614.02 for week ending 2026-08-21; $5,157.82 prior; $4,056.15 baseline) must not be aggregated into `net_sales`.