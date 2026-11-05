# Corrective Action Plan — Health Inspection Reference (`doc_corrective_action_plan.md`)

Health inspection `inspection_id = 1` conducted on `2026-08-10` by `Elena Rostova` (`score = 92`, `result = 'PASS'`). All 3 rows in `inspection_findings` were remediated on `2026-08-11`.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Health Inspection | One row in `health_inspections` (`1` total row, dated `2026-08-10`). |
| Inspection Finding | One row in `inspection_findings` (`3` total rows) linked via `inspection_id`. |
| Closed Finding | An `inspection_findings` row where `resolved_date IS NOT NULL` and `corrective_action` is populated. |
| Sanitation Check | Routine verification logged in `sanitation_checks` (`20` rows from `2026-08-01` to `2026-08-10`). |

## 2. Metrics & Thresholds

- **Inspection Score** = `100` minus severity point deductions (`MODERATE` = 4 points, `MINOR` = 2 points), stored in `health_inspections.score` (`92` for `inspection_id = 1`).
- **Resolution SLA Days** = `JULIANDAY(resolved_date) - JULIANDAY(inspection_date)` joining `inspection_findings` to `health_inspections` on `inspection_id`. Current average: `1.0` day across all `3` findings.
- **Closure Rate** = `COUNT(finding_id) WHERE resolved_date IS NOT NULL` ÷ `COUNT(finding_id)`. Currently `3 / 3` (`100%`).

## 3. Encodings & Closed Findings Register

| Stored value | Column | Meaning | Counts as violation / pass |
| --- | --- | --- | --- |
| `PASS` | `health_inspections.result` | Score ≥ 90 with 0 critical findings (`1` row). | Counts as compliant |
| `MODERATE` | `inspection_findings.severity` | 4-point deduction; requires 24-hour remediation (`1` row). | Counts as violation |
| `MINOR` | `inspection_findings.severity` | 2-point deduction; equipment/labeling wear (`2` rows). | Counts as violation |

| `finding_id` | `finding_code` | `severity` | `resolved_date` | `description` & `corrective_action` |
| --- | --- | --- | --- | --- |
| `1` | `HI-104` | `MODERATE` | `2026-08-11` | **Desc:** Quaternary ammonium sanitizer test strips at the three-compartment sink were expired by four months and showed signs of moisture damage.<br>**Action:** Verified remediation and updated daily sanitation SOP for finding HI-104 (MODERATE): Quaternary ammonium sanitizer test strips at the three-compartment sink were expired by four months and showed signs of moisture damage. |
| `2` | `HI-209` | `MINOR` | `2026-08-11` | **Desc:** Rubber door gasket on the under-counter espresso bar milk reach-in cooler is torn along the bottom edge, preventing a complete seal.<br>**Action:** Verified remediation and updated daily sanitation SOP for finding HI-209 (MINOR): Rubber door gasket on the under-counter espresso bar milk reach-in cooler is torn along the bottom edge, preventing a complete seal. |
| `3` | `HI-315` | `MINOR` | `2026-08-11` | **Desc:** Preparation and discard date labels on two squeeze bottles of house-made vanilla syrup and one bin of cold brew concentrate were smudged and illegible.<br>**Action:** Verified remediation and updated daily sanitation SOP for finding HI-315 (MINOR): Preparation and discard date labels on two squeeze bottles of house-made vanilla syrup and one bin of cold brew concentrate were smudged and illegible. |

## 4. Reporting Caveats

- Date filtering on `inspection_findings` alone defaults to `resolved_date` (`2026-08-11`); join `health_inspections` to filter by `inspection_date` (`2026-08-10`).
- Physical repairs (such as `HI-209`) are logged directly in `inspection_findings.corrective_action` rather than opening new rows in `maintenance_work_orders` (`3` rows) or `equipment` (`15` rows).
- Routine `sanitation_checks` (`20` rows) and `temperature_readings` (`80` rows) are tracked independently of `inspection_findings`.