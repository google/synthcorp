# Store s03 Food Safety Log Reference

Operational summary for Store s03 covering refrigeration, hot holding, temperature monitoring, and sanitation checks across the active logging window (2026-08-01 through 2026-08-20 15:30:00).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Temperature Reading | Logged record in `temperature_readings` capturing equipment thermal state. |
| Sanitation Check | Inspection record in `sanitation_checks` confirming facility hygiene routines. |
| Out-of-Range Event | Temperature reading deviating from cold refrigeration or hot holding compliance boundaries. |
| Food Safety Daily Mart | Aggregated daily store-level compliance records in `ops_mart_food_safety_daily`. |

## 2. Bespoke Metrics & Thresholds

- **Refrigeration Temperature Threshold**: Readings from `temperature_readings.temp_f` must remain $\le 40.0^\circ\text{F}$ for cold holding units; readings $> 40.0^\circ\text{F}$ flag as out-of-range.
- **Hot Holding Temperature Threshold**: Readings from `temperature_readings.temp_f` must remain $\ge 140.0^\circ\text{F}$; readings $< 140.0^\circ\text{F}$ flag as out-of-range.
- **Sanitation Completion Rate** = Completed sanitation checks $\div$ scheduled checks per shift from `sanitation_checks`, evaluated against daily par.
- **Excursion Severity Flag**: Evaluated via `temperature_readings` where excursion duration $> 120$ minutes requires corrective disposal action.

## 3. Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `PASS` | Temperature reading or sanitation check within spec. | Yes |
| `FAIL` | Out-of-range reading or incomplete sanitation task. | No |
| `CORRECTED` | Remediation executed immediately on-site. | Yes |
| `PENDING` | Check initiated but log verification incomplete. | No |

## 4. Reporting Caveats

- `temperature_excursions` and `corrective_actions` contain 0 rows across the network; excursion monitoring relies directly on raw readings in `temperature_readings` (1,281 total network rows).
- Sanitation compliance logs in `sanitation_checks` total 320 network records from 2026-08-01 through 2026-08-20.
- Daily food safety views (`view_food_safety_log_summary_YYYY_MM_DD`) yield 0 rows on specific dates (e.g., 2026-08-07, 2026-08-13, 2026-08-15, and 2026-08-20).
- `ops_mart_food_safety_daily` is populated for 98 rows spanning strictly 2026-08-12 to 2026-08-19; dates outside this range must query base tables.