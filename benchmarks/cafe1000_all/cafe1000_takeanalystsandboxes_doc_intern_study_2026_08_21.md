# Intern Study: Footfall Traffic, Weather, and Conversion

## 1. Terminology

| Term | Definition |
| --- | --- |
| Footfall Count | Total pedestrian entries captured by optical sensors (`footfall_daily`, `footfall_counts_5min`). |
| Store Conversion | Ratio of paying receipt transactions to sensor pedestrian entries per store day. |
| Station Mapping | Association linking store locations to meteorological stations in `wx_station_store_map`. |
| Observation Window | Active measurement period spanning 2026-08-01 through 2026-08-21. |

## 2. Metrics

- **Conversion Rate** = COUNT(`receipt_id`) ÷ SUM(`footfall_count`) from `int_footfall_conversion` (88 rows between 2026-08-08 and 2026-08-19).
- **Average Daily Footfall** = SUM(`footfall_count`) ÷ COUNT(`date`) reading `footfall_daily` (168 records, 24,464.00 total volume, 145.62 daily average).
- **Precipitation Conversion Drag** = SUM(`net_amount`) ÷ SUM(`footfall_count`) grouped by `precipitation_mm` reading `wx_daily_summary` (63 rows) and `fct_footfall` (96 rows).
- **Average Ticket Value** = SUM(`total_amount`) ÷ COUNT(`receipt_id`) reading `receipts` ($178,032.88 across 16,112 rows, $11.05 average).

## 3. Status Encodings

| Stored value | Meaning | Counts |
| --- | --- | --- |
| `completed` | Settled transaction fulfilling register sales; evaluated in conversion numerators. | Yes |
| `voided` | Aborted transaction logged in `receipt_voids` (316 rows); excluded from sales volume. | No |
| `refunded` | Reversed sale logged in `refunds` (40 rows, $264.00 total); excluded from net revenue. | No |
| `ZREL` | Zero-revenue loyalty ledger adjustment; non-converting member event. | No |

## 4. Reporting Caveats

- Sandbox tables `sbx_intern_footfall_vs_sales`, `sbx_intern_weather_join`, and `sbx_intern_weather_daily` hold 0 rows; analysts must join `int_footfall_conversion` (88 rows) or `fct_footfall` (96 rows) to `wx_daily_summary` (63 rows).
- Sensor coverage is restricted to 8 locations: `footfall_sensors` (8 rows) and `wx_station_store_map` (8 rows) monitor only 8 of 26 total stores across 3 weather stations (`wx_stations`).
- Timeframes diverge: `int_footfall_conversion` covers 2026-08-08 to 2026-08-19, whereas `footfall_daily` (168 rows) and `wx_daily_summary` cover 2026-08-01 to 2026-08-21.
- Records for 2026-08-21 are truncated as of simulation timestamp 2026-08-21 14:00:00 and must be filtered out of closed-day benchmarks.