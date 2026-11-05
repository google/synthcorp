# Store s05 Food Safety & Equipment Monitoring Reference

Operational logs for refrigeration, hot holding, and sanitation monitoring through 2026-08-28 15:30:00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Temperature monitoring for refrigeration units in `temperature_readings`. |
| Hot Holding | Temperature monitoring for heated holding units in `temperature_readings`. |
| Sanitation Check | Scheduled store cleanliness assessment recorded in `sanitation_checks`. |
| Excursion | Logged reading violating safe thermal boundaries (`is_out_of_range = true`). |

## 2. Bespoke Metric Formulas & Thresholds

- **Cold Holding Excursion**: `temperature > 41.0` (°F) in `temperature_readings`; triggers corrective action protocol.
- **Hot Holding Excursion**: `temperature < 135.0` (°F) in `temperature_readings`; triggers product discard or rapid reheat.
- **Out-of-Range Reading Count**: `COUNT(reading_id)` WHERE excursion criteria are met. Network has 2 total (`store_id = 2`: 1, `store_id = 6`: 1; Store s05: 0).
- **Sanitation Completion Total**: `COUNT(check_id)` in `sanitation_checks`; 448 completed checks logged system-wide between 2026-08-01 and 2026-08-28.

## 3. Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `COMPLETED` | Sanitation audit performed and signed off. | Yes |
| `MISSED` | Scheduled check skipped during operational window. | No |
| `PASS` | Temperature reading within regulatory limits. | Yes |
| `FAIL` | Out-of-range reading requiring equipment adjustment. | No |

## 4. Reporting Caveats

- Store s05 logged zero out-of-range temperature readings; isolated excursions occurred exclusively at `store_id = 2` (1 count) and `store_id = 6` (1 count).
- The `temperature_readings` table contains 1,793 total operational records across all stores.
- Dedicated excursion event logging in `temperature_excursions` contains 0 rows; all excursion analysis must query `temperature_readings` directly.
- Aggregated food safety reporting in `ops_mart_food_safety_daily` comprises 189 rows covering the date range 2026-08-12 to 2026-08-27.