# Store s07 Food Safety Log Reference

Operational monitoring window: 2026-08-01 to 2026-08-15 across 960 system temperature readings and 240 sanitation checks.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Temperature log for milk and reach-in refrigeration units; target ≤ 41°F. |
| Hot Holding | Temperature log for hot food, water baths, and holding cabinets; target ≥ 135°F. |
| Sanitation Check | Scheduled store-level hygiene task recorded in `sanitation_checks`. |
| Excursion | Any recorded temperature reading violating standard cold or hot holding limits. |

## 2. Metrics & Thresholds

- **Cold Holding Excursion** = `temperature_readings.temperature_f` > 41.0°F for equipment types designated as refrigeration.
- **Hot Holding Excursion** = `temperature_readings.temperature_f` < 135.0°F for equipment types designated as warming or hot holding.
- **Sanitation Completion Rate** = COUNT(`sanitation_checks.check_id`) WHERE `status = 'COMPLETED'` ÷ COUNT(`sanitation_checks.check_id`).
- **Health Finding Variance** = COUNT(`inspection_findings.finding_id`) resulting from `health_inspections.inspection_id` on 2026-08-10.

## 3. Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `COMPLETED` | Sanitation check performed and verified on schedule. | Yes |
| `MISSED` | Scheduled sanitation interval closed without entry. | No |
| `IN_RANGE` | Equipment reading satisfies operational holding parameters. | Yes |
| `OUT_OF_RANGE` | Reading breached parameter bounds; requires corrective review. | No |

## 4. Reporting Caveats

- `temperature_excursions` contains 0 rows; all out-of-range events must be derived directly from raw `temperature_readings` and daily summary views (`view_food_safety_log_summary_2026_08_*`).
- Daily log views on 2026-08-07, 2026-08-13, and 2026-08-15 returned 0 rows due to batch reporting skips.
- The single recorded health inspection occurred at 2026-08-10 10:00:00 with 3 logged `inspection_findings` on 2026-08-11; do not join findings to non-inspection days.
- Pre-aggregated metrics in `ops_mart_food_safety_daily` span only 2026-08-12 through 2026-08-14 (38 total rows across all stores).