# Food Safety Log Monitoring Reference

Operational window: 2026-08-01 to 2026-08-06 across company stores, covering 384 temperature readings and 96 completed sanitation checks across 120 equipment units and 32 storage locations.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Refrigeration Log | Scheduled log measuring cold holding storage units; target threshold is ≤ 40°F. |
| Hot Holding Log | Scheduled log measuring prepared warm food equipment; target threshold is ≥ 140°F. |
| Excursion | Any recorded temperature reading strictly outside mandated safe holding ranges. |
| Sanitation Check | Routine sanitation station review logged in `sanitation_checks` table (96 total records). |

## 2. Bespoke Metrics & Thresholds

- **Temperature Excursion Count** = COUNT(`reading_id`) WHERE `is_out_of_range = TRUE` (or reading outside limits). Store 3 (count = 1), Store 7 (count = 1), Store 8 (count = 1); Store 1 has 0 out of range.
- **Sanitation Completion Rate** = COUNT(`check_id`) WHERE `status = 'COMPLETED'` ÷ scheduled checks. 96 checks recorded between 2026-08-01 and 2026-08-06.
- **Critical Excursion Action Threshold** = Any single reading > 40°F (cold holding) or < 140°F (hot holding) persisting ≥ 2 consecutive readings triggers maintenance logging.

## 3. Status Encodings

| Stored value | Meaning | Compliance count |
| --- | --- | --- |
| `COMPLETED` | Sanitation check fully performed and verified by shift lead. | Yes |
| `PASS` | Temperature reading within allowable holding tolerance (381 readings). | Yes |
| `OUT_OF_RANGE` | Holding temperature breach flagged across stores 3, 7, and 8 (3 readings). | No |
| `PENDING` | Scheduled check awaiting employee verification log entry. | No |

## 4. Reporting Caveats

- Store 1 (`store_id = 1`) had zero out-of-range temperature excursions across all 384 network readings.
- Out-of-range readings are isolated to store 3 (1 excursion), store 7 (1 excursion), and store 8 (1 excursion).
- `temperature_excursions` table contains 0 formal root-cause tickets; excursion metrics are derived directly from `temperature_readings`.
- Views `view_food_safety_log_summary_2026_08_01` through `2026_08_06` track daily compliance snapshots (1 to 3 daily summary rows).