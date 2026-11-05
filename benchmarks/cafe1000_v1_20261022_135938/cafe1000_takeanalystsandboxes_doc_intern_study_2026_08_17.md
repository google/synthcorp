# Footfall, Weather, and Conversion Study (sbx_intern)

## Terminology

| Term | Definition |
| --- | --- |
| Footfall Capture | Raw entrance traffic recorded in `footfall_counts_5min` (1,088 rows) and summarized in `footfall_daily` (136 rows). |
| Weather Station Map | Store-to-station linkage defined in `wx_station_store_map` connecting 8 stores to 3 weather stations. |
| Conversion Rate | Ratio of completed POS receipts in `fct_receipts` or `receipts` to total captured footfall visits. |
| Intern Sandbox Tables | Temporary exploratory tables (`sbx_intern_footfall_vs_sales`, `sbx_intern_weather_join`, `sbx_intern_weather_daily`). |

## Metric Formulas

- **Daily Footfall Conversion** = COUNT(`receipt_id`) FROM `fct_receipts` ÷ SUM(`footfall_count`) FROM `footfall_daily`. Evaluated per `store_id` and `date`.
- **Precipitation Correlation** = SUM(`gross_amount`) FROM `receipts` grouped by `precipitation` values in `wx_daily_summary` (51 records, 2026-08-01 to 2026-08-17).
- **Hourly Walk-In Density** = SUM(`in_count`) FROM `footfall_counts_5min` aligned to `wx_hourly_observations` (1,224 observations) by store timestamp.
- **Conversion Variance** = (`int_footfall_conversion` conversion rate − baseline conversion rate) reading `store_id` across the 64 integrated pipeline rows.

## Status Encodings

| Stored value | Meaning | Counts toward conversion |
| --- | --- | --- |
| `ACTIVE` | Functional sensor logging events in `footfall_sensors` (8 sensors total). | Yes |
| `COMPLETED` | Fully tendered sale in `receipts` (12,953 rows) or `fct_receipts` (6,378 rows). | Yes |
| `VOID` | Voided sale in `receipt_voids` (255 rows) or `pos_voids_raw` (223 rows). | No |
| `REFUND` | Reversal recorded in `refunds` (32 rows, $168.00 gross value). | No |

## Reporting Caveats

- All three sandbox feature tables (`sbx_intern_footfall_vs_sales`, `sbx_intern_weather_join`, `sbx_intern_weather_daily`) have 0 rows; join directly against `footfall_daily` and `wx_daily_summary`.
- Coverage is restricted: `wx_station_store_map` covers only 8 stores across 3 weather stations, though the enterprise has 26 stores.
- Pre-aggregated conversion table `int_footfall_conversion` covers only 2026-08-08 through 2026-08-15 (64 rows), whereas raw sensor feeds cover 2026-08-01 through 2026-08-17.
- Reporting mart table `rpt_footfall_conversion_daily` currently contains 0 rows and cannot be used for dashboard outputs.