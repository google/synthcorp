# Store s04 County Health Inspection Reference

Official inspection conducted on 2026-08-10 10:00:00 at store `s04` (Central Square, `store_id = 4`) by Marcus Vance, County Environmental Health. Inspection score: 88 (`health_inspections.score`), result: `Pass with Violations`.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Pass with Violations | Official compliance status indicating conditional operational approval with itemized non-compliance citations. |
| Warewashing Quat Sanitizer | Chemical sanitizer requiring concentration between 150 ppm and 400 ppm at the warewashing station. |
| Cold Holding Temperature | Mandated refrigeration storage limit for dairy, requiring reach-in temperatures ≤ 41°F. |
| Physical Facility Gap | Exterior boundary defect allowing pest/light penetration, requiring repair within 10 calendar days. |

## 2. Metrics and Thresholds

- **Cold Holding Excursion**: `temperature_readings.temperature` > 41°F. Reach-in milk cooler measured at 45°F; triggers mandatory milk discard if held > 4 hours (`FC-4-602.11`).
- **Quat Sanitizer Deficit**: Chemical concentration < 150 ppm. Measured at 100 ppm (target range 150–400 ppm), requiring chemical bladder replacement (`FC-3-501.16`).
- **Correction Timeline**: 10 calendar days max allowed for physical maintenance resolution (`FC-6-501.111`).
- **Inspection Final Score**: `health_inspections.score = 88` (scale 0–100), based on 1 Critical, 1 Major, and 1 Minor deduction.

## 3. Severity and Finding Encodings

| Stored value | Meaning | Counts toward score deduction |
| --- | --- | --- |
| `FC-3-501.16` | Critical severity: Warewashing quat sanitizer concentration at 100 ppm | Yes |
| `FC-4-602.11` | Major severity: Cold holding temperature violation on milk cooler at 45°F | Yes |
| `FC-6-501.111` | Minor severity: Physical maintenance light gap on rear delivery door sweep | Yes |
| `Pass with Violations` | Official inspection compliance status recorded in `health_inspections.result` | Yes |

## 4. Reporting Caveats

- All 3 finding records (`finding_id` 1, 2, 3) have `resolved_date = NULL` as of `2026-08-10 10:00:00`.
- The database contains exactly 1 row in `health_inspections` and 3 rows in `inspection_findings` across the 20 store locations.
- Corrective actions are mandated per citation code; milk cooler corrective action explicitly mandates monitoring hourly logs.
- Queries linking findings must join `health_inspections.inspection_id = inspection_findings.inspection_id` on `inspection_id = 1`.