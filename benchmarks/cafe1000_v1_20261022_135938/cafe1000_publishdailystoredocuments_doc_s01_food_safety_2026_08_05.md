# Store s01 Food Safety Log Operational Reference

Operational monitoring window: 2026-08-01 to 2026-08-05 15:30:00 across 320 `temperature_readings` and 80 `sanitation_checks`.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Temperature Excursion | Any record in `temperature_readings` where measured temperatures breach holding boundaries. |
| Sanitation Check | Shift-level inspection logged in `sanitation_checks` verifying store cleanliness protocols. |
| Holding Unit | Monitored refrigeration or hot holding equipment logged under store equipment assets. |

## 2. Metric Formulas & Thresholds

- **Out of Range Count** = COUNT(`reading_id`) WHERE reading breaches safe holding parameters; Store 1 (`store_id` = 1), Store 2 (`store_id` = 2), and Store 8 (`store_id` = 8) recorded exactly 1 out-of-range event each.
- **Completed Sanitation Check Total** = COUNT(`check_id`) in `sanitation_checks`; exactly 80 completed check records logged across the network for 2026-08-01 through 2026-08-05.
- **Excursion Incident Threshold** = `out_of_range_count` ≥ 1 flags an operational deviation requiring immediate corrective action.

## 3. Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `PASS` | Temperature reading within refrigeration or hot holding tolerance. | Yes |
| `FAIL` | Out-of-range reading; Store 1, Store 2, and Store 8 each hold 1 event. | No |
| `COMPLETED` | Fully executed sanitation checklist entry across 80 system records. | Yes |

## 4. Reporting Caveats

- Out-of-range readings are isolated to `store_id` 1 (1 count), `store_id` 2 (1 count), and `store_id` 8 (1 count); all other units in the 320 temperature logs remained compliant.
- Sanitation checks total 80 entries covering 2026-08-01 through 2026-08-05; incomplete or scheduled-only tasks post 0 rows.
- Daily food safety views (`view_food_safety_log_summary_YYYY_MM_DD`) partition summaries across 10 total daily partition rows from 2026-08-01 to 2026-08-05.
- Data cutoff is 2026-08-05 15:30:00; readings post-dating this timestamp are omitted from flash aggregates.