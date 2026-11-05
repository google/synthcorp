# Store s03 Food Safety Log Summary

## Terminology

| Term | Definition |
| --- | --- |
| Out-of-Range Reading | A `temperature_readings` entry falling outside cold holding or hot holding limits. |
| Sanitation Check | A verified hygiene or cleaning cycle logged in `sanitation_checks`. |
| Excursion | Sustained out-of-spec event requiring an entry in `temperature_excursions`. |

## Metrics & Thresholds

- **Cold Holding Threshold**: `temp_value` ≤ 41.0°F read from `temperature_readings`. Values > 41.0°F flag out-of-range.
- **Hot Holding Threshold**: `temp_value` ≥ 135.0°F read from `temperature_readings`. Values < 135.0°F flag out-of-range.
- **Out-of-Range Incident Rate**: SUM(`is_out_of_range`) / COUNT(`reading_id`) from `temperature_readings`. Estate total is 4 incidents across 768 readings (store 1: 1, store 2: 1, store 4: 1, store 7: 1; store 3: 0).
- **Sanitation Completion Total**: COUNT(`check_id`) from `sanitation_checks`. 192 completed checks recorded estate-wide between 2026-08-01 and 2026-08-12.

## Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `PASS` | Reading or checklist meets safe operating boundaries. | Yes |
| `FAIL` | Reading out of spec or sanitation incomplete. | No |
| `CORRECTED` | Remediation performed immediately during observation. | Yes |

## Reporting Caveats

- Store s03 logged zero out-of-range temperature readings; all 4 system out-of-range logs belong to stores 1, 2, 4, and 7 (1 event each).
- Table `temperature_excursions` contains 0 rows; isolated reading excursions did not escalate to reportable hold events.
- Health inspection on 2026-08-10 10:00:00 produced 3 records in `inspection_findings` on 2026-08-11; do not join directly to routine daily sanitation checks.
- Estate log coverage spans 2026-08-01 through 2026-08-12 across 768 temperature readings and 192 sanitation checks.