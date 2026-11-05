# Store s06 Food Safety Log Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| Temperature Reading | Logged temperature entry in `temperature_readings` (832 rows enterprise-wide). |
| Temperature Excursion | Out-of-spec refrigeration or hot holding event stored in `temperature_excursions` (0 rows logged). |
| Sanitation Check | Routine sanitation task logged in `sanitation_checks` (208 total records enterprise-wide). |
| Food Safety Summary | Aggregated daily compliance log stored in `ops_mart_food_safety_daily` (13 rows) and date-specific views. |

## 2. Metrics

- **Refrigeration Violation Count** = COUNT(`temperature_readings`) WHERE `temperature` > 41.0°F for cold storage units.
- **Hot Holding Violation Count** = COUNT(`temperature_readings`) WHERE `temperature` < 135.0°F for warming units.
- **Excursion Incident Total** = COUNT(`temperature_excursions`); baseline state contains 0 excursion events.
- **Sanitation Completion Total** = COUNT(`sanitation_checks`); runs 208 completed checks between 2026-08-01 and 2026-08-13.

## 3. Status Encodings

| Stored value | Meaning | Counts as compliant |
| --- | --- | --- |
| `COMPLIANT` | Reading within safe holding tolerances (refrigeration ≤ 41°F, hot holding ≥ 135°F). | Yes |
| `EXCURSION` | Holding temperature out of range; requires remediation. | No |
| `RESOLVED` | Out-of-range holding condition remedied via `corrective_actions` (0 rows recorded). | Yes |
| `MISSED` | Required sanitation or temperature check log omitted during shift window. | No |

## 4. Reporting Caveats

- `view_food_safety_log_summary_2026_08_07` and `view_food_safety_log_summary_2026_08_13` have 0 rows; summary logs on these dates cannot be queried via flash views.
- Both `temperature_excursions` and `corrective_actions` contain 0 records network-wide despite 832 raw rows in `temperature_readings`.
- A single enterprise health inspection occurred on 2026-08-10 10:00:00 (`health_inspections`), yielding 3 entries in `inspection_findings` on 2026-08-11.
- All store s06 logs operate on `America/Los_Angeles` local time; data extraction ends at simulation timestamp 2026-08-13 15:30:00.