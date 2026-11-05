# Store s05 Food Safety Log Summary

Operational window 2026-08-01 to 2026-08-12 covering 768 `temperature_readings` and 192 completed `sanitation_checks` across 120 equipment units.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Continuous refrigeration monitored via `temperature_readings` for chilled storage. |
| Hot Holding | Heated holding monitored via `temperature_readings` for prepared items. |
| Sanitation Check | Scheduled station audit logged in `sanitation_checks`. |
| Temperature Excursion | A `temperature_readings` entry where recorded degrees breach safe operating limits. |

## 2. Bespoke Metrics & Thresholds

- **Refrigeration Safe Limit**: `reading_value` ≤ 40.0°F in `temperature_readings` for cold holding equipment.
- **Hot Holding Safe Limit**: `reading_value` ≥ 140.0°F in `temperature_readings` for hot holding equipment.
- **Excursion Reading Rate**: `COUNT(*)` WHERE `is_out_of_range = 1` ÷ `COUNT(*)` from `temperature_readings`. Target = 0.00%.
- **Sanitation Completion Rate**: `COUNT(*)` WHERE `status = 'COMPLETED'` ÷ scheduled checks from `sanitation_checks`. Threshold = 100.0%.

## 3. Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `COMPLETED` | Sanitation routine executed and verified; 192 records network-wide. | Yes |
| `IN_RANGE` | Equipment temperature within food safety operational bounds. | Yes |
| `OUT_OF_RANGE` | Temperature excursion requiring corrective intervention. | No |

## 4. Reporting Caveats

- Store s05 (`store_id = 5`) maintained zero out-of-range temperature readings; excursions across the chain were limited to `store_id` 1 (1), `store_id` 2 (1), `store_id` 4 (1), and `store_id` 7 (1).
- The 192 rows in `sanitation_checks` run from 2026-08-01 through 2026-08-12 with 100% completion across all operational days.
- `view_food_safety_log_summary_2026_08_07` contains 0 rows due to an unpopulated daily view snapshot; raw tables must be queried for 2026-08-07.
- Dedicated excursion logs in `temperature_excursions` contain 0 rows; all excursion analysis must derive directly from `temperature_readings`.