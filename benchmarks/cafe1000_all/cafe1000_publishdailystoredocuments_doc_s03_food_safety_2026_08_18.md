# Store s03 Food Safety Log Summary

Summary of refrigeration, hot holding, and sanitation monitoring for store `s03` (`store_id = 6`) across the active operational window (2026-08-01 through 2026-08-18).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Temperature Excursion | Any recorded temperature falling outside refrigeration (<= 41°F) or hot holding (>= 135°F) safe ranges in `temperature_readings`. |
| Sanitation Check | Routine facility checklist event recorded in `sanitation_checks` to confirm sanitation compliance. |
| Out of Range Count | Distinct equipment inspection events flagged with unsafe thermal status (`out_of_range_count`). |

## 2. Bespoke Metrics & Thresholds

- **Out of Range Count** = COUNT(`reading_id`) WHERE `store_id = 6` AND (`temp_value` > 41.0 FOR cold OR `temp_value` < 135.0 FOR hot); Store `s03` evaluates to exactly 1 out-of-range occurrence (`out_of_range_count = 1`).
- **Refrigeration Threshold** = `temp_value` <= 41.0°F from `temperature_readings`.
- **Hot Holding Threshold** = `temp_value` >= 135.0°F from `temperature_readings`.
- **Sanitation Completion Rate** = COUNT(`check_id`) WHERE `status = 'COMPLETED'` / COUNT(`check_id`) from `sanitation_checks`.

## 3. Status Encodings

| Stored value | Meaning | Counts as compliant |
| --- | --- | --- |
| `COMPLETED` | Sanitation check finished and verified. Total chain checks: 288 rows. | Yes |
| `IN_RANGE` | Equipment reading meets thermal critical control limits. Total chain readings: 1,152 rows. | Yes |
| `OUT_OF_RANGE` | Equipment reading breached safe threshold. Store `s03` (`store_id = 6`) has 1 instance. | No |

## 4. Reporting Caveats

- Out-of-range temperature alerts for Store `s03` (`store_id = 6`) must query base table `temperature_readings` directly; `temperature_excursions` has 0 rows populated.
- Chain-wide sanitation checks reflect 288 total rows between 2026-08-01 and 2026-08-18 across all units.
- Incident tracking must reference `incident_reports` (33 total chain rows), as `corrective_actions` contains 0 rows.
- Health inspections contain 1 inspection event chain-wide dated 2026-08-10 with 3 items logged in `inspection_findings`.