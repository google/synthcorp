# Store s04 Corrective Action Plan (CAP) Reference

## Terminology

| Term | Definition |
| --- | --- |
| CAP | Corrective Action Plan resolving County Environmental Health inspection findings. |
| Pass with Violations | Operational status granted when inspection score is 88/100, pending violation resolution. |
| Cold Holding | Storage standard requiring reach-in milk coolers to maintain temperatures ≤ 41°F. |
| Quat Sanitizer | Warewashing sanitizer requiring active quaternary ammonium concentration of 150–400 ppm. |

## Remediation Metrics and Thresholds

- **Sanitizer Concentration Threshold**: Concentration in `sanitation_checks` must satisfy 150 ppm ≤ `concentration_ppm` ≤ 400 ppm (Finding 1 failed at 100 ppm).
- **Cold Holding Temperature Threshold**: Temperature in `temperature_readings` must satisfy `temp_f` ≤ 41°F (Finding 3 failed at 45°F).
- **Finding Resolution Rate**: Computed as `COUNT(resolved_date) / COUNT(finding_id)` from `inspection_findings`; evaluates to 3/3 (100%) on 2026-08-11.

## Status and Severity Encodings

| Stored value | Meaning | Counts as Open Violation |
| --- | --- | --- |
| `Critical` | FC-3-501.16: Warewashing quat sanitizer concentration at 100 ppm | No (resolved 2026-08-11) |
| `Major` | FC-4-602.11: Milk cooler holding temperature at 45°F | No (resolved 2026-08-11) |
| `Minor` | FC-6-501.111: Physical facility worn door sweep with light gap | No (resolved 2026-08-11) |
| `Pass with Violations` | Official outcome for `inspection_id = 1` with score 88 | Yes (inspection status) |

## Corrective Actions and Log Verification

- **FC-3-501.16**: Warewashing dispenser recalibrated, sanitizer restored to active 200 ppm, and prep stations sanitized.
- **FC-6-501.111**: Fitted replacement door sweep on rear delivery door to eliminate light gap.
- **FC-4-602.11**: Recalibrated reach-in milk cooler refrigeration unit and restored holding temperature ≤ 41°F.
- **Staff Re-Training**: Store s04 staff completed re-training on temperature verification logs and chemical titration logging on 2026-08-11.

## Reporting Caveats

- All 3 findings for `inspection_id = 1` have `resolved_date = '2026-08-11'`; queries filtering for unresolved findings (`resolved_date IS NULL`) return 0 rows.
- The inspection date is `2026-08-10 10:00:00` conducted by inspector Marcus Vance; CAP remediation was fully completed within 24 hours.
- `corrective_action` text is stored verbatim as identical composite strings across all three rows in `inspection_findings`.