# Store s08 Food Safety Log Summary

Operational window 2026-08-01 to 2026-08-25: 1,601 network temperature readings, 400 completed sanitation checks, and 0 rows in `temperature_excursions`.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Refrigeration equipment log targeting internal temperature ≤ 41°F. |
| Hot Holding | Heating unit log targeting internal temperature ≥ 135°F. |
| Temperature Excursion | A `temperature_readings` record breaching safe operational boundaries. |
| Sanitation Check | Scheduled store-level checklist item logged in `sanitation_checks`. |

## 2. Metric Formulas & Thresholds

- **Cold Holding Excursion** = `temperature_readings.temperature` > 41.0°F.
- **Hot Holding Excursion** = `temperature_readings.temperature` < 135.0°F.
- **Out-of-Range Count** = COUNT(`temperature_readings.id`) breaching unit temperature bounds. System totals: Store 1 (1), Store 3 (1), Store 6 (1), Store 8 (0).
- **Sanitation Compliance Volume** = COUNT(`sanitation_checks.id`) across shift periods (400 records network-wide).

## 3. Sanitation & Check Encodings

| Stored value | Meaning | Counts as compliant |
| --- | --- | --- |
| `PASS` | Completed check meeting temperature and hygiene thresholds. | Yes |
| `FAIL` | Out-of-range temperature or incomplete cleaning action. | No |
| `CORRECTED` | Deviation mitigated immediately on shift. | Yes |

## 4. Reporting Caveats

- Store s08 (`store_id = 8`) logged 0 out-of-range readings; all 3 historical breaches occurred at `store_id` 1, 3, and 6 (1 count each).
- Dedicated table `temperature_excursions` contains 0 rows; queries must calculate breaches directly from `temperature_readings` (1,601 rows).
- Daily food safety views report 0 rows on 2026-08-07, 2026-08-13, 2026-08-15, 2026-08-20, and 2026-08-23 (`view_food_safety_log_summary_*`).
- Regulatory logs contain exactly 1 entry in `health_inspections` (2026-08-10 10:00:00) tied to 3 records in `inspection_findings`.