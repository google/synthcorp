# Store s07 Food Safety Log Summary

Operational window 2026-08-01 to 2026-08-22 across 26 stores, covering 1,409 temperature readings and 352 completed sanitation checks.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Continuous refrigeration monitoring logged in `temperature_readings`. |
| Hot Holding | High-temperature storage tracking recorded in `temperature_readings`. |
| Sanitation Check | Routine equipment and surface audit stored in `sanitation_checks`. |
| Excursion | Logged reading outside statutory bounds requiring corrective action. |

## 2. Food Safety Metrics & Thresholds

- **Out-of-Range Temperature Count** = `COUNT(*)` WHERE `is_out_of_range = TRUE` from `temperature_readings`. Across the network, exactly 2 excursions occurred: `store_id = 2` (1 reading) and `store_id = 4` (1 reading). Store s07 has 0 out-of-range records.
- **Sanitation Completion Rate** = `COUNT(check_id)` WHERE `status = 'COMPLETED'` ÷ scheduled checks from `sanitation_checks`. Threshold: 100% per operating daypart.
- **Cold Holding Threshold** = Temperature logged in `degrees_celsius` must remain ≤ 4.0°C (39.2°F).
- **Hot Holding Threshold** = Temperature logged in `degrees_celsius` must remain ≥ 60.0°C (140.0°F).

## 3. Status Encodings

| Stored value | Meaning | Counts as compliant |
| --- | --- | --- |
| `COMPLETED` | Sanitation audit performed and signed off (352 rows in `sanitation_checks`). | Yes |
| `IN_RANGE` | Temperature reading within mandatory safe temperature limits. | Yes |
| `OUT_OF_RANGE` | Excursion exceeding thresholds (1 event at `store_id = 2`, 1 at `store_id = 4`). | No |
| `MISSED` | Required inspection window lapsed without a submitted check. | No |

## 4. Reporting Caveats

- `temperature_readings` captures 1,409 logs between 2026-08-01 and 2026-08-22; no excursions originated from store s07.
- `sanitation_checks` contains 352 verified logs spanning 2026-08-01 through 2026-08-22.
- The 1 corporate health inspection was logged on 2026-08-10 10:00:00, yielding 3 findings in `inspection_findings` on 2026-08-11.
- Daily summaries in `view_food_safety_log_summary_YYYY_MM_DD` contain 0 rows on 2026-08-07, 2026-08-13, 2026-08-15, and 2026-08-20 due to view generation timing.