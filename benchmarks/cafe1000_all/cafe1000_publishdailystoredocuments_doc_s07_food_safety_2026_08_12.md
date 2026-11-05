# Store s07 Food Safety Log Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| Temperature Reading | Log in `temperature_readings` evaluating equipment holding temperatures (768 total rows). |
| Out of Range | Reading exceeding critical control limits (refrigeration > 41°F or hot holding < 135°F). |
| Sanitation Check | Periodic hygiene and cleaning inspection logged in `sanitation_checks` (192 total rows). |

## 2. Metric Formulas and Thresholds

- **Out-of-Range Incidents** = COUNT(`reading_id`) WHERE `is_out_of_range = TRUE`; exactly 4 store-level events logged system-wide (`store_id` 1: 1, `store_id` 2: 1, `store_id` 4: 1, `store_id` 7: 1).
- **Store s07 Excursion Count** = COUNT(*) FROM `temperature_readings` WHERE `store_id = 7` AND `is_out_of_range = TRUE` (threshold: 0; actual: 1).
- **Sanitation Check Volume** = COUNT(`check_id`) FROM `sanitation_checks` across the window 2026-08-01 to 2026-08-12 (192 checks).

## 3. Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `COMPLETED` | Sanitation check performed and signed off. | Yes |
| `MISSED` | Scheduled sanitation interval unfulfilled. | No |
| `NORMAL` | Holding temperature within safe operating band. | Yes |
| `OUT_OF_RANGE` | Holding temperature breached safe threshold. | No |

## 4. Reporting Caveats

- `temperature_excursions` and `corrective_actions` tables contain 0 rows; out-of-range events must be queried directly from `temperature_readings`.
- Store s07 (`store_id` = 7) accounts for 1 of the 4 chain-wide out-of-range temperature logs.
- Daily food safety views span 2026-08-01 through 2026-08-12, but `view_food_safety_log_summary_2026_08_07` has 0 rows.
- Health inspections contain 1 historical log (`health_inspections` on 2026-08-10 10:00:00) with 3 records in `inspection_findings`.