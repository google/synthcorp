# Store s08 Food Safety Log Summary

## 1. Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Continuous refrigeration unit monitoring logged in `temperature_readings`. |
| Hot Holding | Heated display and water station temperature logging in `temperature_readings`. |
| Sanitation Check | Daily verified hygiene and sanitization task recorded in `sanitation_checks`. |
| Excursion | Any recorded temperature exceeding safe food storage limits (`out_of_range_count`). |

## 2. Bespoke Metrics & Thresholds

- **Out of Range Count** = COUNT(`reading_id`) WHERE `store_id = 7` AND `is_out_of_range = TRUE`. Store s08 logged exactly 1 out-of-range temperature reading across the monitoring period.
- **Completed Sanitation Rate** = COUNT(`check_id`) WHERE `store_id = 7` AND `status = 'COMPLETED'` ÷ COUNT(`check_id`) scheduled. Chain-wide `sanitation_checks` tracks 256 total logs across 2026-08-01 to 2026-08-16.
- **Daily Food Safety Coverage** = COUNT(DISTINCT `log_date`) populated in `ops_mart_food_safety_daily` (51 total network-level store-days recorded between 2026-08-12 and 2026-08-15).

## 3. Status Encodings

| Stored Value | Meaning | Counts Toward Compliance |
| --- | --- | --- |
| `COMPLETED` | Sanitation routine executed and verified by supervisor. | Yes |
| `MISSED` | Mandatory sanitation interval elapsed without record. | No |
| `IN_RANGE` | Equipment reading meets FDA refrigeration/hot-hold threshold. | Yes |
| `OUT_OF_RANGE` | Excursion flagged for corrective action (`out_of_range_count = 1`). | No |

## 4. Reporting Caveats

- Store s08 maps to internal database key `store_id = 7`; filtering by label `'s08'` directly in raw logs fails.
- System-wide `temperature_readings` contains 1024 records; Store 7 contributes 1 excursion event.
- Sanitation checks prior to 2026-08-01 are purged; queries must restrict dates to the active operational window (2026-08-01 to 2026-08-16).
- `ops_mart_food_safety_daily` only aggregates dates 2026-08-12 through 2026-08-15; earlier dates must be queried directly from `temperature_readings` and `sanitation_checks`.