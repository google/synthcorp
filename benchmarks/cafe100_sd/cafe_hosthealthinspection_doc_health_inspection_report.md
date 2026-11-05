# Official County Health Inspection Report — 2026-08-10

County health inspection executed on `2026-08-10` (simulation timestamp `2026-08-10 10:00:00`): 1 row in `health_inspections` (`inspection_id = 1`), 3 rows in `inspection_findings` (`finding_id` 1 to 3), conducted by inspector `Elena Rostova` with an overall score of `92` and result `PASS`.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Inspection Record | One row in `health_inspections` (`inspection_id = 1`, `inspection_date = '2026-08-10'`, `inspector_name = 'Elena Rostova'`). |
| Inspection Finding | One violation row in `inspection_findings` linked via `inspection_id`. |
| Unresolved Finding | Any `inspection_findings` row where `resolved_date IS NULL` (currently 3 of 3 rows). |

## 2. Metrics & Thresholds

- **Inspection Score** = `health_inspections.score` (`92`), computed as 100 minus point deductions from `inspection_findings` (`MODERATE` = 4 pts, `MINOR` = 2 pts).
- **Unresolved Findings Count** = `COUNT(*)` FROM `inspection_findings` WHERE `resolved_date IS NULL` (equals `3`).
- **Supporting Compliance Logs** = `sanitation_checks` (`18` rows, `2026-08-01` to `2026-08-09`), `temperature_readings` (`72` rows), `water_filter_changes` (`2` rows on `2026-08-07`), and `permits_licenses` (`4` rows, dated `2026-06-02`).

## 3. Result, Severity & Finding Encodings

| Column | Stored Value | Meaning / Count | Counts as Open Violation |
| --- | --- | --- | --- |
| `result` | `PASS` | Overall inspection outcome (`score = 92`, 1 inspection). | No |
| `severity` | `MODERATE` | 4-point deduction (`finding_id = 1`, code `HI-104`). | Yes (`resolved_date IS NULL`) |
| `severity` | `MINOR` | 2-point deduction (`finding_id IN (2, 3)`, codes `HI-209`, `HI-315`). | Yes (`resolved_date IS NULL`) |

## 4. Inspection Findings Detail (`inspection_id = 1`)

| `finding_id` | `finding_code` | `severity` | `resolved_date` | `description` | `corrective_action` |
| --- | --- | --- | --- | --- | --- |
| 1 | `HI-104` | `MODERATE` | `NULL` | Quaternary ammonium sanitizer test strips at the three-compartment sink were expired by four months and showed signs of moisture damage. | Discard expired test strips immediately, restock with a new sealed roll of quat test strips, and mount a waterproof wall dispenser away from sink splash zones. |
| 2 | `HI-209` | `MINOR` | `NULL` | Rubber door gasket on the under-counter espresso bar milk reach-in cooler is torn along the bottom edge, preventing a complete seal. | Order and install an OEM replacement magnetic door gasket and add weekly gasket integrity checks to the closing manager duties. |
| 3 | `HI-315` | `MINOR` | `NULL` | Preparation and discard date labels on two squeeze bottles of house-made vanilla syrup and one bin of cold brew concentrate were smudged and illegible. | Relabel affected containers with verified prep dates, switch to dissolvable water-resistant food rotation labels with permanent markers, and brief prep staff during shift huddle. |

## 5. Reporting Caveats

- All 3 rows in `inspection_findings` have `resolved_date IS NULL` as of `2026-08-10 10:00:00`; filter with `resolved_date IS NULL` (never `= ''`) to query open corrective actions.
- `sanitation_checks` (`18` rows) only covers `2026-08-01` through `2026-08-09` and does not include the `2026-08-10` inspection date.