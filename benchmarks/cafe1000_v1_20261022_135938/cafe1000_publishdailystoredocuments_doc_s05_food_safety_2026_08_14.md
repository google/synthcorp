# Store s05 Food Safety Monitoring Reference

Operational logs cover 896 system records in `temperature_readings` and 224 records in `sanitation_checks` between 2026-08-01 and 2026-08-14.

## Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Unit temperature monitoring logged in `temperature_readings` for refrigeration units. |
| Hot Holding | Temperature logs in `temperature_readings` ensuring safe heated food storage. |
| Sanitation Check | Hygiene inspection logged in `sanitation_checks` (224 total system rows). |
| Excursion Event | Temperature logged outside defined operating limits (`is_out_of_range = TRUE`). |

## Bespoke Metrics & Thresholds

- **Out-of-Range Frequency** = COUNT(`reading_id`) WHERE `is_out_of_range = TRUE`. Store s05 (`store_id` = 3) records an `out_of_range_count` of 1.
- **Sanitation Completion Rate** = COUNT(`check_id`) WHERE `status = 'COMPLETED'` ÷ COUNT(`check_id`) scheduled across the 2026-08-01 to 2026-08-14 window.
- **Refrigeration Threshold** = Temperature readings where `temperature_value` > 41.0°F flag as out of range.
- **Hot Holding Threshold** = Temperature readings where `temperature_value` < 135.0°F flag as out of range.

## Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `COMPLETED` | Sanitation audit executed and verified. | Yes |
| `PENDING` | Scheduled check awaiting employee execution. | No |
| `FAILED` | Check failed hygiene or temperature limits. | No |

## Reporting Caveats

- Store s05 maps internally to `store_id` = 3; queries must filter on `store_id = 3` to isolate its records.
- For `store_id` = 3, exactly 1 temperature observation is out of range (`out_of_range_count` = 1) across the monitoring period.
- `sanitation_checks` spans 2026-08-01 to 2026-08-14 with 224 total rows across all 20 network stores.
- Daily food safety views `view_food_safety_log_summary_2026_08_07` and `view_food_safety_log_summary_2026_08_13` return 0 rows.