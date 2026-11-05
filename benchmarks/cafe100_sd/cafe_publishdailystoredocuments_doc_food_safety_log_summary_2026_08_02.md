# Food Safety Log Summary — 2026-08-02 15:30:00

## 1. Terminology

| Term | Definition |
| --- | --- |
| Temperature Reading | A row in `temperature_readings` (16 total database rows) logging `temperature_f` and `within_range` at `reading_ts`. |
| Sanitation Check | A row in `sanitation_checks` (4 total rows across `2026-08-01` to `2026-08-02`). |
| Monitored Refrigeration | The 4 active cooling units (`equipment_id` IN (7, 8, 9, 10)) out of 15 rows in `equipment` (commissioned `2026-05-03`). |

## 2. Metrics & Thresholds

- **Safe Temperature Range** = `temperature_f` <= 40.0°F for cooling units; sets `within_range = 1`.
- **Out-of-Range Exceptions** = COUNT(`reading_id`) WHERE `within_range = 0`. For the `2026-08-02` afternoon window (`reading_id` 9 through 16), out-of-range count = 0.
- **Window Temperature Bounds** = MIN(`temperature_f`) is 35.0°F (`reading_id` 15); MAX(`temperature_f`) is 39.5°F (`reading_id` 16).
- **Sanitation Compliance Rate** = `passed_sanitation_checks` ÷ (`passed_sanitation_checks` + `failed_sanitation_checks`). All 8 readings show 2 passed and 0 failed (100%).

## 3. Status Encodings & Summary Log

| Stored value | Meaning | Counts as compliant |
| --- | --- | --- |
| `within_range = 1` | Temperature within safe operating threshold (8 of 8 window readings). | Yes |
| `within_range = 0` | Out-of-range temperature excursion (0 window readings). | No |

| `reading_id` | `equipment_id` | `equipment_name` | `reading_ts` | `temperature_f` | `within_range` | `passed_sanitation_checks` | `failed_sanitation_checks` |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 9 | 10 | Walk-in Refrigerator | 2026-08-02 14:43:36 | 38.5 | 1 | 2 | 0 |
| 10 | 7 | Under-Counter Refrigerator 1 | 2026-08-02 14:36:11 | 37.5 | 1 | 2 | 0 |
| 11 | 8 | Under-Counter Refrigerator 2 | 2026-08-02 14:01:14 | 39.0 | 1 | 2 | 0 |
| 12 | 9 | Pastry Display Case | 2026-08-02 14:45:48 | 38.0 | 1 | 2 | 0 |
| 13 | 7 | Under-Counter Refrigerator 1 | 2026-08-02 14:02:37 | 37.0 | 1 | 2 | 0 |
| 14 | 8 | Under-Counter Refrigerator 2 | 2026-08-02 14:05:00 | 36.5 | 1 | 2 | 0 |
| 15 | 9 | Pastry Display Case | 2026-08-02 14:37:38 | 35.0 | 1 | 2 | 0 |
| 16 | 10 | Walk-in Refrigerator | 2026-08-02 14:57:58 | 39.5 | 1 | 2 | 0 |

## 4. Reporting Caveats

- Zero out-of-range readings (`within_range = 0`) occurred in this batch (`reading_id` 9–16); no equipment excursions are cited.
- `temperature_readings` holds 16 total rows; `reading_id` 1–8 belong to prior windows.
- `passed_sanitation_checks` (2) and `failed_sanitation_checks` (0) repeat per reading row; do not sum them across `reading_id` or they will overstate the 4 rows in `sanitation_checks`.
- `health_inspections`, `inspection_findings`, `incident_reports`, and `maintenance_work_orders` all contain 0 rows.