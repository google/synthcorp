# Store s02 Food Safety Log Summary

Operational food safety log covering refrigeration, hot holding, and sanitation checks across 1,345 `temperature_readings` and 336 `sanitation_checks` (2026-08-01 through 2026-08-21).

## Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Refrigeration units monitored between 33°F and 41°F in `temperature_readings`. |
| Hot Holding | Heated display or holding equipment maintained at ≥ 135°F in `temperature_readings`. |
| Sanitation Check | Scheduled store cleanliness audit recorded in `sanitation_checks` table. |
| Excursion | Logged reading breaching equipment safety boundaries; store s02 recorded 0 out-of-range readings. |

## Bespoke Formulas and Thresholds

- **Out-of-Range Frequency** = COUNT(`reading_id`) WHERE `is_out_of_range = 1` or outside safety limits. Network total = 2 events (`store_id` 3: 1, `store_id` 8: 1; Store s02 / `store_id` 2: 0).
- **Sanitation Completion Rate** = COUNT(`check_id`) WHERE `status = 'COMPLETED'` ÷ COUNT(`check_id`) scheduled; 336 checks completed across all stores.
- **Formal Health Violation Count** = COUNT(`finding_id`) in `inspection_findings` (3 findings recorded on 2026-08-11 from 1 inspection on 2026-08-10).

## Status Encodings

| Stored Value | Meaning | Counts Toward Compliance |
| --- | --- | --- |
| `COMPLETED` | Sanitation audit executed and logged | Yes |
| `PASSED` | Equipment temperature within food safety tolerance | Yes |
| `OUT_OF_RANGE` | Equipment reading breached bounds; triggers review | No |
| `PENDING` | Scheduled check awaiting store execution | No |

## Reporting Caveats

- Store s02 maintained 0 out-of-range temperature logs; peer stores logged 2 total out-of-range readings (`store_id` 3 with 1, `store_id` 8 with 1).
- The `temperature_excursions` table contains 0 rows; all out-of-range readings are tracked directly in `temperature_readings` (1,345 rows).
- Sanitation records (`sanitation_checks`: 336 rows) span 2026-08-01 through 2026-08-21; reporting marts (`ops_mart_food_safety_daily`: 107 rows) begin only on 2026-08-12.
- A single external health inspection occurred on 2026-08-10 10:00:00 resulting in 3 inspection findings on 2026-08-11.