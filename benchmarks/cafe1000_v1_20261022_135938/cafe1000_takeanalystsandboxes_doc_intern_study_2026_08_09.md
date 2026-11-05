# Footfall Traffic, Weather, and Store Conversion Reference

Operational window: 2026-08-01 to 2026-08-09, timezone America/Los_Angeles.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Sensor Traffic | In-store entry events logged by 8 devices in `footfall_sensors`. |
| Weather Mapping | Meteorological association between 3 `wx_stations` and stores via `wx_station_store_map`. |
| Store Conversion | Ratio of completed POS receipts to entrance counts for a store-day. |
| Intern Sandbox | Exploratory models (`sbx_intern_footfall_vs_sales`, `sbx_intern_weather_join`, `sbx_intern_weather_daily`) staging correlation runs. |

## 2. Bespoke Metric Formulas

- **Store Conversion Rate** = COUNT(`fct_receipts.receipt_id`) ÷ SUM(`fct_footfall.traffic_count`), aggregated by store and date; materialized in `int_footfall_conversion` (8 rows on 2026-08-08).
- **Daily Footfall Volume** = SUM(`count`) from `footfall_counts_5min` (576 rows) rolled up into `footfall_daily` (72 rows, average ticket/amount 134.54).
- **Daily Weather Metrics** = Arithmetic summary of observations from `wx_hourly_observations` (648 rows) collapsed into `wx_daily_summary` (27 rows, gross amount 6.40).

## 3. Transaction Status Encodings

| Stored value | Meaning | Counts toward conversion |
| --- | --- | --- |
| `completed` | Settled sale in `receipts` (6,854 rows) or `fct_receipts` (803 rows). | Yes |
| `void` | Cancelled pre-tender order in `receipt_voids` (136 rows). | No |
| `refund` | Post-tender reversal in `refunds` (16 rows, gross amount $72.00). | No |

## 4. Reporting Caveats

- All three sandbox tables (`sbx_intern_footfall_vs_sales`, `sbx_intern_weather_join`, `sbx_intern_weather_daily`) contain 0 rows; production queries must target `int_footfall_conversion` or `footfall_daily`.
- Footfall sensor and weather feeds cover only 8 stores out of 20 total `stores` in the network.
- Fact tables `fct_footfall` (8 rows) and `int_footfall_conversion` (8 rows) contain unified data strictly for 2026-08-08.
- Weather observations are limited to 3 stations in `wx_stations`; unmapped stores cannot be imputed.