# Store s02 Food Safety & Sanitation Monitoring Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Refrigerated equipment monitored to prevent bacterial growth. |
| Hot Holding | Heated stations monitored to maintain minimum serving temperatures. |
| Excursion | Reading logged outside defined equipment temperature limits. |
| Sanitation Check | Scheduled checklist entry recorded in `sanitation_checks`. |

## 2. Bespoke Metrics & Thresholds

- **Cold Holding Threshold**: `temperature` <= 41.0°F from `temperature_readings`. Values > 41.0°F trigger an out-of-range flag.
- **Hot Holding Threshold**: `temperature` >= 135.0°F from `temperature_readings`. Values < 135.0°F trigger an out-of-range flag.
- **Out-of-Range Reading Rate**: COUNT(`reading_id` WHERE `is_out_of_range = TRUE`) ÷ COUNT(`reading_id`). Store s02 logged 0 excursions; stores 1, 3, and 6 logged 1 excursion each across 1,601 total records.
- **Sanitation Completion Rate**: COUNT(`check_id` WHERE `status = 'COMPLETED'`) ÷ COUNT(`check_id`) from `sanitation_checks` (400 total rows across the network).

## 3. Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `PASS` | Temperature reading within defined tolerance. | Yes |
| `OUT_OF_RANGE` | Temperature breached safe holding limit. | No |
| `COMPLETED` | Sanitation procedure executed and verified. | Yes |
| `MISSED` | Scheduled sanitation interval lapsed without logging. | No |

## 4. Reporting Caveats

- Store s02 recorded zero temperature excursions; out-of-range events across the network are limited to store 1 (1 count), store 3 (1 count), and store 6 (1 count).
- `sanitation_checks` coverage spans 2026-08-01 to 2026-08-25 (400 records); null check completions must not be imputed as compliant.
- `ops_mart_food_safety_daily` covers 2026-08-12 through 2026-08-24 (153 rows); dates prior to 2026-08-12 require direct aggregation from base operational tables.
- Network health inspection records contain 1 inspection on 2026-08-10 with 3 inspection findings on 2026-08-11; external findings are distinct from daily internal log tables.