# Weather Data Dictionary (`wx_`)

Operational state as of 2026-08-01 08:00:00: 3 meteorological stations, 8 store proximity mappings, and 0 ingested telemetry records.

## Terminology

| Term | Definition |
| --- | --- |
| Weather Station | Physical sensor source registered in `wx_stations` (3 rows). |
| Proximity Mapping | Store-to-sensor association link in `wx_station_store_map` (8 rows). |
| Hourly Observation | Time-series telemetry row in `wx_hourly_observations` (0 rows). |
| Daily Summary | Rollup row in `wx_daily_summary` (0 rows) tracking diurnal extremes. |

## Metric Formulas and Thresholds

- **Daily Mean Temperature** = `(temp_min_c + temp_max_c) / 2.0` reading from `wx_daily_summary`.
- **Aggregate Precipitation** = `SUM(precipitation_mm)` reading from `wx_hourly_observations`.
- **Proximity Assignment Threshold** = `distance_km` from `wx_station_store_map`; associations require `distance_km <= 25.0`.
- **Precipitation Event** = Flagged when `precipitation_mm > 0.0` within an observation hour.

## Status and Mapping Encodings

| Stored value | Meaning | Included in reporting |
| --- | --- | --- |
| `PRIMARY` | Closest mapped station in `wx_station_store_map`. | Yes |
| `BACKUP` | Secondary failover station in `wx_station_store_map`. | Yes |
| `ACTIVE` | Operational station transmitting data in `wx_stations`. | Yes |
| `OFFLINE` | Decommissioned or unreachable station in `wx_stations`. | No |

## Reporting Caveats

- Exactly 8 of the 20 total `stores` possess mapping entries in `wx_station_store_map`; inner joins drop 12 stores from weather-adjusted analyses.
- Both `wx_hourly_observations` and `wx_daily_summary` contain 0 rows as of 2026-08-01 08:00:00; telemetry queries will return empty sets until pipelines run.
- The 3 rows in `wx_stations` correspond to the system's 3 distinct operational `regions`.