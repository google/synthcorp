# Store s01 Food Safety Log Summary

## 1. Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Monitored refrigeration units preserving chilled items below safe thresholds. |
| Hot Holding | Monitored heating units holding prepared product above safe thresholds. |
| Excursion | A reading recorded outside standard operating limits in `temperature_readings`. |
| Sanitation Check | Scheduled store-level cleaning and sanitizing verification in `sanitation_checks`. |

## 2. Metric Formulas and Thresholds

- **Out-of-Range Count** = `COUNT(*)` from `temperature_readings` where `store_id = 1` and `is_out_of_range = TRUE` (or reading outside prescribed equipment limits); store s01 has exactly 1 out-of-range reading.
- **Sanitation Completion Count** = `COUNT(*)` from `sanitation_checks` where `store_id = 1` and `status = 'COMPLETED'`.
- **Cold Holding Threshold** = Equipment target temperature ≤ 41°F; readings above 41°F trigger excursion logging.
- **Hot Holding Threshold** = Equipment target temperature ≥ 135°F; readings below 135°F trigger excursion logging.

## 3. Status Encodings

| Stored Value | Meaning | Counts Toward Compliance |
| --- | --- | --- |
| `COMPLETED` | Sanitation check performed and verified on schedule. | Yes |
| `MISSED` | Scheduled sanitation window elapsed without verification. | No |
| `PASS` | Temperature reading falls within equipment range limits. | Yes |
| `FAIL` | Temperature reading out of range (`out_of_range_count = 1` for store 1). | No |

## 4. Reporting Caveats

- Operating logs span 2026-08-01 through 2026-08-11 across 704 total `temperature_readings` and 176 `sanitation_checks`.
- Store s01 (`store_id = 1`) contains exactly 1 logged out-of-range reading across the monitoring window.
- The reporting view `view_food_safety_log_summary_2026_08_07` has 0 rows, whereas adjacent daily summary views contain between 1 and 4 rows.
- Health inspection data reflects 1 inspection on 2026-08-10 10:00:00 and 3 findings logged on 2026-08-11.