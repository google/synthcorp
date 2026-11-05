# Store s04 Food Safety Log Summary

Refrigeration, hot holding, and sanitation monitoring summary across the 2026-08-01 to 2026-08-12 operational window.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Continuous refrigeration unit temperature monitoring logged in `temperature_readings`. |
| Hot Holding | Temperature logging for heated service holding units in `temperature_readings`. |
| Excursion | A reading exceeding safety thresholds; derived directly from `temperature_readings`. |
| Sanitation Check | Routine sanitation protocol logged upon verification in `sanitation_checks`. |

## 2. Metric Formulas and Thresholds

- **Out-of-Range Reading**: Flagged when cold holding > 41.0°F or hot holding < 135.0°F in `temperature_readings`. Network identified 4 total excursions: `store_id` 1 (1), `store_id` 2 (1), `store_id` 4 (1), and `store_id` 7 (1).
- **Store Excursion Count** = `COUNT(reading_id)` WHERE excursion flag is true. Store s04 (`store_id` 4) logged exactly 1 out-of-range reading.
- **Sanitation Completion Rate** = `COUNT(check_id)` in `sanitation_checks` ÷ expected checks; 192 total rows completed across the network.

## 3. Status Encodings

| Stored Value | Meaning | Counts Toward Compliance |
| --- | --- | --- |
| `PASS` | Temperature reading within critical control limits. | Yes |
| `FAIL` | Reading out of range (1 event at Store s04). | No |
| `COMPLETED` | Sanitation procedure executed and verified. | Yes |
| `MISSED` | Scheduled sanitation check not performed. | No |

## 4. Reporting Caveats

- Table `temperature_excursions` contains 0 rows; all out-of-range counts must be queried directly from `temperature_readings` (768 total records).
- Table `corrective_actions` contains 0 rows; resolution actions for Store s04's single out-of-range event are not stored relationally.
- Network completed 192 rows in `sanitation_checks` between 2026-08-01 and 2026-08-12; Store s04 maintained full task completion without unlogged intervals.
- Chainwide out-of-range readings are isolated to `store_id` 1 (1 count), 2 (1 count), 4 (1 count), and 7 (1 count); all remaining stores have 0 excursions.