# Food Safety & Temperature Monitoring Reference

Operational reference for food safety compliance logs as of 2026-08-01 15:30:00 across active store equipment, covering 64 temperature reading records and 16 sanitation checks.

## Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Continuous refrigeration monitoring targeting temperatures ≤ 41.0°F. |
| Hot Holding | Warming equipment monitoring targeting temperatures ≥ 135.0°F. |
| Out-of-Range Reading | Single record in `temperature_readings` breaching safe operational thresholds. |
| Sanitation Check | Scheduled hygiene and sanitization task logged in `sanitation_checks`. |

## Metrics & Thresholds

- **Out-of-Range Reading Count** = `COUNT(*)` FROM `temperature_readings` WHERE `is_out_of_range = TRUE`. Baseline log yields 1 out-of-range reading for `store_id = 1` and 1 for `store_id = 4`.
- **Completed Sanitation Check Total** = `COUNT(*)` FROM `sanitation_checks` WHERE `status = 'COMPLETED'` (16 records on 2026-08-01).
- **Cold Holding Limit** = `temp_f` > 41.0 on refrigeration equipment triggers an excursion.
- **Hot Holding Limit** = `temp_f` < 135.0 on holding equipment triggers an excursion.

## Status Encodings

| Stored Value | Meaning | Counts Toward Compliance |
| --- | --- | --- |
| `COMPLETED` | Sanitation check executed and logged during the operational shift. | Yes |
| `MISSED` | Scheduled sanitation interval closed without entry. | No |
| `IN_RANGE` | Equipment reading satisfies safe holding range. | Yes |
| `OUT_OF_RANGE` | Equipment reading violates hot or cold thresholds (1 each for stores 1 and 4). | No |

## Reporting Caveats

- `view_food_safety_log_summary_2026_08_01` contains exactly 2 exception rows: `store_id = 1` (`out_of_range_count = 1`) and `store_id = 4` (`out_of_range_count = 1`).
- The operational database contains 64 total rows in `temperature_readings` and 16 total rows in `sanitation_checks` for the 2026-08-01 reporting date.
- The 2 active out-of-range events correspond directly to the 2 logged records in `iot_alerts`.
- Sanitation counts must query `sanitation_checks` directly; `store_task_completions` contains 0 rows.