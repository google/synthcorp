# Food Safety Log Summary: Refrigeration, Hot Holding, and Sanitation

Network operational log coverage 2026-08-01 to 2026-08-04 15:30:00: 256 `temperature_readings` and 64 `sanitation_checks`.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Temperature log targeting commercial refrigeration units maintained at or below 41.0°F. |
| Hot Holding | Temperature log targeting hot holding equipment maintained at or above 135.0°F. |
| Out of Range | Any temperature reading violating the safe minimum/maximum threshold for the target equipment unit. |
| Sanitation Check | Scheduled store cleanliness, chemical ppm validation, and hygiene station log (`sanitation_checks`). |

## 2. Metric Formulas and Thresholds

- **Cold Holding Breach Rate** = COUNT(`reading_id`) WHERE `temp_reading > 41.0` AND `unit_type = 'REFRIGERATION'` ÷ COUNT(`reading_id`).
- **Hot Holding Breach Rate** = COUNT(`reading_id`) WHERE `temp_reading < 135.0` AND `unit_type = 'HOT_HOLDING'` ÷ COUNT(`reading_id`).
- **Out of Range Count** = COUNT(`reading_id`) WHERE `is_out_of_range = 1`. Total recorded out of range across network is 3: `store_id` 3 (1 reading), `store_id` 4 (1 reading), and `store_id` 7 (1 reading).
- **Sanitation Completion Rate** = COUNT(`check_id`) WHERE `status = 'COMPLETED'` ÷ COUNT(`check_id`), evaluated against 64 total records.

## 3. Status and Reading Encodings

| Stored value | Meaning | Counts |
| --- | --- | --- |
| `IN_RANGE` | Temperature reading within critical food safety thresholds. | Yes |
| `OUT_OF_RANGE` | Reading breached bounds; observed in store 3 (1), store 4 (1), and store 7 (1). | Yes |
| `COMPLETED` | Sanitation tasks performed, measured, and verified on schedule. | Yes |
| `MISSED` | Required sanitation interval elapsed without an employee submission. | Yes |

## 4. Reporting Caveats

- Despite 3 out-of-range temperature readings (`store_id` 3, 4, and 7 each logging 1), `temperature_excursions` has 0 rows and `corrective_actions` has 0 rows; log failures were not escalated into formal tickets.
- Daily aggregation views (`view_food_safety_log_summary_YYYY_MM_DD`) contain 2 rows on 2026-08-01, 1 on 2026-08-02, 1 on 2026-08-03, and 3 on 2026-08-04.
- `sanitation_checks` table totals 64 rows across the network; logs after 15:30:00 on 2026-08-04 are outside the current database snapshot.