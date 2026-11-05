# Intern Footfall Traffic, Weather, and Conversion Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| Sensor Footfall | Pedestrian volume captured across 8 `footfall_sensors`, logged in `footfall_counts_5min` (832 rows) and aggregated in `footfall_daily` (104 rows). |
| Weather Mapping | Geographic linkage connecting 8 target stores to 3 weather monitoring stations via `wx_station_store_map`. |
| Store Conversion | Ratio of transacting customer receipts to total store traffic, modeled in `int_footfall_conversion` (40 rows). |
| Intern Sandbox | Intermediate modeling staging family comprising `sbx_intern_footfall_vs_sales`, `sbx_intern_weather_join`, and `sbx_intern_weather_daily`. |

## 2. Bespoke Metrics

- **Store Conversion Rate** = COUNT(`receipt_id`) from `fct_receipts` ÷ SUM(`footfall_count`) from `fct_footfall`; baseline window 20260808 to 20260812 across 40 store-day rows.
- **Daily Footfall Volume** = SUM(`footfall_count`) from `footfall_daily`; totals 104 rows averaging 139.65 visits across the 2026-08-01 to 2026-08-13 operational window.
- **Hourly Weather Impact** = AVG(`temperature`) and SUM(`precipitation`) from `wx_hourly_observations` (936 rows) grouped by `station_id` and joined via `wx_station_store_map`.
- **Daily Station Observation Mean** = AVG(`precipitation_amount`) from `wx_daily_summary` (39 rows, Gross Amount $9.70, Average $0.25).

## 3. Status Encodings

| Stored value | Meaning | Counts toward conversion |
| --- | --- | --- |
| `ACTIVE` | Store with calibrated sensor hardware and operational receipt feeds. | Yes |
| `INACTIVE` | Unmonitored locations lacking entries in `footfall_sensors` (12 of 20 stores). | No |
| `ZREL` | Non-revenue loyalty or zero-receipt transaction scan. | No |

## 4. Reporting Caveats

- All three tables in the intern analysis family (`sbx_intern_footfall_vs_sales`, `sbx_intern_weather_join`, `sbx_intern_weather_daily`) contain 0 rows.
- Coverage is limited to 8 monitored stores across 3 weather stations; 12 of the 20 total chain stores have no sensor integration.
- `rpt_footfall_conversion_daily` and `footfall_sensor_health` contain 0 rows; production queries must pull directly from `int_footfall_conversion` or `footfall_daily`.
- Transformed fact tables (`fct_footfall`, `fct_receipts`) span only 2026-08-08 through 2026-08-12, whereas raw tables (`receipts`, `footfall_daily`) cover 2026-08-01 through 2026-08-13.