# Store s06 Food Safety & Temperature Monitoring Reference

Operational monitoring reference for store refrigeration, hot holding, and sanitation checks across the 2026-08-01 to 2026-08-10 window.

## Terminology

| Term | Definition |
| --- | --- |
| Refrigeration Hold | Cold holding unit logged in `temperature_readings`; safe threshold ≤ 41°F. |
| Hot Hold | Heated storage unit logged in `temperature_readings`; safe threshold ≥ 135°F. |
| Out-of-Range Reading | A log entry in `temperature_readings` violating cold or hot holding limits. |
| Sanitation Check | Routine sanitation tasks logged in `sanitation_checks` per shift. |

## Bespoke Metric Formulas and Thresholds

- **Out-of-Range Count** = `COUNT(reading_id)` WHERE `is_out_of_range = TRUE` in `temperature_readings`. Exactly four stores report out-of-range readings: `store_id` 2 (1), 5 (1), 6 (1), and 8 (1).
- **Sanitation Completion Rate** = `COUNT(check_id WHERE status = 'COMPLETED')` ÷ `COUNT(check_id)` from `sanitation_checks` (160 total rows company-wide).
- **Safe Holding Compliance** = (`COUNT(reading_id)` − `COUNT(reading_id WHERE is_out_of_range = TRUE)`) ÷ `COUNT(reading_id)` across the 640 rows in `temperature_readings`.

## Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `COMPLETED` | Sanitation check executed and verified. | Yes |
| `MISSED` | Required shift sanitation checklist not completed. | No |
| `IN_RANGE` | Temperature reading within legal holding tolerance. | Yes |
| `OUT_OF_RANGE` | Excursion logged (store 6 / s06 has 1 logged excursion). | No |

## Reporting Caveats

- Exactly four stores recorded an out-of-range temperature: `store_id` 2 (1), 5 (1), 6 (1), and 8 (1); all remaining 16 stores have 0 out-of-range events.
- Aggregate daily summary views vary daily: `view_food_safety_log_summary_2026_08_07` has 0 rows, while `view_food_safety_log_summary_2026_08_10` contains 4 rows.
- The 160 rows in `sanitation_checks` cover 2026-08-01 through 2026-08-10; joining against equipment requires matching `equipment_id` against the 120 registered rows in `equipment`.
- Store s06 maps to `store_id` 6 in `dim_store` and `stores`. Filter specifically on `store_id = 6` to isolate s06 logs.