# Footfall Traffic, Weather, and Conversion Study Reference

Operational state as of 2026-08-25 14:00:00 across 26 stores, 8 footfall sensors, and 3 weather stations.

## Terminology

| Term | Definition |
| --- | --- |
| Sensor Footfall | Pedestrian visits tracked by `footfall_sensors` (8 rows) in `footfall_counts_5min` (1,600 rows) and `footfall_daily` (200 rows). |
| Weather Station | External meteorological feed from `wx_stations` (3 rows) tied to retail units via `wx_station_store_map` (8 rows). |
| Store Conversion | Footfall-to-purchase conversion compiled in `int_footfall_conversion` (112 rows). |
| Intern Sandbox | Inactive analysis tables `sbx_intern_footfall_vs_sales`, `sbx_intern_weather_join`, and `sbx_intern_weather_daily` (0 rows each). |

## Metric Formulas and Thresholds

- **Daily Footfall Volume** = SUM(`footfall_counts_5min.count`) aggregated by store and date; matches `footfall_daily` (200 rows, 2026-08-01 to 2026-08-25).
- **Store Conversion Rate** = COUNT(`fct_receipts.receipt_id`) ÷ `fct_footfall.footfall_count` evaluated in `int_footfall_conversion` across the 2026-08-08 to 2026-08-24 window.
- **Precipitation Total** = SUM(`wx_daily_summary.precipitation_amount`) or hourly accumulation from `wx_hourly_observations` (1,800 rows).
- **Daily Temperature Range** = MAX(`wx_hourly_observations.temp_f`) − MIN(`wx_hourly_observations.temp_f`) per station across 75 records in `wx_daily_summary`.

## Reporting Caveats

- Intern staging tables `sbx_intern_footfall_vs_sales`, `sbx_intern_weather_join`, and `sbx_intern_weather_daily` contain 0 rows; queries must source directly from `int_footfall_conversion` (112 rows) or `fct_footfall` (128 rows).
- Sensor instrumentation is limited: only 8 stores appear in `wx_station_store_map` and `footfall_sensors`, leaving 18 of the 26 total stores without footfall or local weather data.
- Downstream view `rpt_footfall_conversion_daily` contains 0 rows and cannot be used for reporting.
- Date coverage varies: `footfall_daily` and `wx_daily_summary` span 2026-08-01 through 2026-08-25, whereas unified model `int_footfall_conversion` only covers 2026-08-08 through 2026-08-24.