# Store s06 Food Safety Log Summary

Operational window 2026-08-01 through 2026-08-20 across 1,281 system temperature readings and 320 sanitation checks.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Refrigerated unit temperature logging in `temperature_readings`. |
| Hot Holding | Heated display unit temperature logging in `temperature_readings`. |
| Sanitation Check | Daily surface and chemical sanitizer verification logged in `sanitation_checks`. |
| Excursion | Out-of-range temperature event requiring intervention. |

## 2. Bespoke Metrics & Thresholds

- **Refrigeration Excursion Threshold**: `temperature_readings.temp_f > 41.0` for cold holding equipment; flags reading as out-of-range.
- **Hot Holding Excursion Threshold**: `temperature_readings.temp_f < 135.0` for hot holding stations; flags reading as out-of-range.
- **Sanitation Completion Rate**: COUNT(`sanitation_checks.check_id`) WHERE `status = 'COMPLETED'` ÷ expected daily check count.
- **Store Compliance Flag**: Evaluated via `ops_mart_food_safety_daily.compliance_flag` (98 rows, 2026-08-12 to 2026-08-19).

## 3. Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `COMPLETED` | Sanitation task verified and signed off. | Yes |
| `MISSED` | Required sanitation cycle omitted. | No |
| `IN_RANGE` | Logged reading within target threshold. | Yes |
| `OUT_OF_RANGE` | Logged reading breached critical control limits. | No |

## 4. Reporting Caveats

- Table `temperature_excursions` contains 0 rows; all out-of-range events must be queried directly from `temperature_readings` using threshold conditions.
- Zero rows exist in `view_food_safety_log_summary_*` for dates 2026-08-07, 2026-08-13, 2026-08-15, and 2026-08-20.
- `corrective_actions` contains 0 rows; equipment out-of-range events carry no automated remediation linkage.
- Formal health inspection data contains exactly 1 record on 2026-08-10 10:00:00 with 3 logged `inspection_findings` dated 2026-08-11.