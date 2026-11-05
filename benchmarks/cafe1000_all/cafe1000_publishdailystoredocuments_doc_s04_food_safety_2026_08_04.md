# Store s04 Food Safety Log Summary

## Terminology

| Term | Definition |
| --- | --- |
| Out-of-Range Reading | Logged temperature in `temperature_readings` exceeding cold/hot threshold bounds. |
| Sanitation Check | Routine hygiene inspection row logged in `sanitation_checks`. |
| Refrigeration Unit | Cold storage equipment tracked in `equipment` required to hold <= 40°F. |
| Hot Holding Unit | Food warmer equipment tracked in `equipment` required to hold >= 140°F. |

## Metric Formulas and Thresholds

- **Out-of-range count** = COUNT(`reading_id`) WHERE `is_out_of_range = 1`. Network total is 3 across `store_id` 3, 4, and 7 (1 event each).
- **Refrigeration threshold** = `temperature` <= 40.0°F from `temperature_readings`. Values > 40.0°F flag excursion.
- **Hot holding threshold** = `temperature` >= 140.0°F from `temperature_readings`. Values < 140.0°F flag excursion.
- **Sanitation completion total** = COUNT(`check_id`) WHERE `status = 'COMPLETED'` from `sanitation_checks`.

## Status Encodings

| Stored Value | Meaning | Counts Toward Compliance |
| --- | --- | --- |
| `COMPLETED` | Sanitation inspection performed and verified. | Yes |
| `PASS` | Temperature reading within defined equipment threshold. | Yes |
| `FAIL` | Temperature reading out of range (requires corrective action). | No |

## Reporting Caveats

- Store 4 (`store_id` = 4) logged exactly 1 out-of-range temperature reading across the active window (2026-08-01 through 2026-08-04); `store_id` 3 and `store_id` 7 also have exactly 1.
- Network log volume contains 256 rows in `temperature_readings` and 64 rows in `sanitation_checks`.
- The `temperature_excursions` table contains 0 rows; out-of-range events are queried directly via `temperature_readings` flags.
- Daily food safety log summary views account for 2 rows on 2026-08-01, 1 row on 2026-08-02, 1 row on 2026-08-03, and 3 rows on 2026-08-04.