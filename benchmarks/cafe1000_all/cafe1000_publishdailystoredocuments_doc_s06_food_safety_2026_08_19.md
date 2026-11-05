# Store s06 Food Safety & Temperature Monitoring

Store 6 (`s06`) operational food safety log for refrigeration, hot holding, and sanitation checks across the 2026-08-01 to 2026-08-19 reporting window.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Refrigeration units monitored to maintain safe holding temperature at or below 41°F. |
| Hot Holding | Warming units monitored to maintain food holding temperature at or above 135°F. |
| Sanitation Check | Periodic hygiene and chemical sanitizer log entry stored in `sanitation_checks`. |
| Out of Range | Any temperature reading in `temperature_readings` breaching safe holding limits. |

## 2. Bespoke Metrics & Thresholds

- **Out of Range Count** = COUNT(`reading_id`) WHERE `is_out_of_range = TRUE` in `temperature_readings`; store 6 recorded 1 event, store 1 recorded 2 events.
- **Sanitation Check Completion** = COUNT(`check_id`) in `sanitation_checks` WHERE `status = 'COMPLETED'`; evaluates against all scheduled checks across the 304 logged records.
- **Log Compliance Rate** = COUNT(`reading_id`) logged ÷ scheduled reading slots per store per daypart; target is 1.00.

## 3. Status Encodings

| Stored value | Meaning | Counts |
| --- | --- | --- |
| `COMPLETED` | Sanitation inspection or cleaning task verified and signed off | Yes |
| `MISSED` | Scheduled check skipped during the operational window | No |
| `NORMAL` | Logged temperature reading fell within certified safe operating range | Yes |
| `OUT_OF_RANGE` | Logged temperature breached threshold; triggers review | No |

## 4. Reporting Caveats

- System-wide `temperature_readings` has 1,217 rows; store 6 has 1 out-of-range event and store 1 has 2 out-of-range events.
- The `temperature_excursions` table contains 0 rows; analysts must count breaches directly from `temperature_readings`.
- `sanitation_checks` spans 2026-08-01 through 2026-08-19 across 304 records; missed time slots do not post dummy rows.
- Pre-aggregated mart `ops_mart_food_safety_daily` contains 85 rows covering only 2026-08-12 to 2026-08-18; queries outside this range must query raw logs.