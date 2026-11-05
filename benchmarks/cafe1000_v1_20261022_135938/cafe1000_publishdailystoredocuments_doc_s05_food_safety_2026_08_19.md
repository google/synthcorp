# Store s05 Food Safety Log Summary

Operational temperature monitoring and sanitation tracking covering 1,217 temperature readings and 304 sanitation checks logged between 2026-08-01 and 2026-08-19.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Refrigeration Log | Scheduled temperature audit of chilled storage equipment logged in `temperature_readings`. |
| Hot Holding Log | Operational verification of thermal cabinets and warmers holding prepared product. |
| Sanitation Check | Task completion event recorded in `sanitation_checks` verifying station hygiene. |
| Excursion Event | Temperature reading captured outside safe operational threshold parameters. |

## 2. Bespoke Metric Formulas and Thresholds

- **Refrigeration Safe Range** = `temperature_readings.temperature` between 34.0°F and 40.0°F; values above 40.0°F flag out-of-range.
- **Hot Holding Safe Range** = `temperature_readings.temperature` ≥ 140.0°F; values below 140.0°F flag out-of-range.
- **Out-of-Range Count** = COUNT(`reading_id`) WHERE `is_out_of_range = 1` across specified equipment.
- **Sanitation Completion Rate** = COUNT(`sanitation_checks.check_id`) WHERE `status = 'COMPLETED'` ÷ total scheduled checks.

## 3. Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `PASS` | Temperature measurement or sanitization task within operational standard. | Yes |
| `FAIL` | Out-of-range temperature requiring immediate equipment adjustment or disposal. | No |
| `COMPLETED` | Sanitation routine performed, verified, and logged in `sanitation_checks`. | Yes |
| `MISSED` | Scheduled sanitation interval passed without documented execution. | No |

## 4. Reporting Caveats

- Out-of-range readings network-wide concentrate in two units: `store_id: 1` logged 2 out-of-range events, and `store_id: 6` logged 1 out-of-range event; Store s05 logged 0 excursions.
- A total of 304 `sanitation_checks` and 1,217 `temperature_readings` are registered between 2026-08-01 and 2026-08-19.
- Table `temperature_excursions` contains 0 rows; excursion counts must be derived directly from `temperature_readings` or matched against the 38 records in `iot_alerts`.
- Across all locations, exactly 1 health inspection is logged (`health_inspections` on 2026-08-10 10:00:00), which produced 3 records in `inspection_findings`.