# Store Food Safety Log Summary — Operational Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| Refrigeration Check | Cold-holding monitoring recorded in `temperature_readings` targeting $\le 41^\circ\text{F}$. |
| Hot Holding Check | Heat-retention monitoring recorded in `temperature_readings` targeting $\ge 135^\circ\text{F}$. |
| Sanitation Check | Surface, equipment, and station cleaning log recorded in `sanitation_checks`. |
| Out of Range Excursion | Any recorded temperature exceeding critical cold or hot holding regulatory limits. |

## 2. Metric Formulas and Thresholds

- **Out-of-range Temperature Reading**: Count of records where `temperature_readings.temperature` violates holding limits; store_id 7 logged 1 excursion, store_id 8 logged 1 excursion, and Store s04 logged 0 excursions out of 1,729 total network readings.
- **Completed Sanitation Check Total**: Sum of completed entries in `sanitation_checks`; network total is 432 completed records between 2026-08-01 and 2026-08-27.
- **Cold Holding Safety Limit**: Value in `temperature_readings.temperature` must not exceed $41^\circ\text{F}$ for active dairy and food chillers.
- **Hot Holding Safety Limit**: Value in `temperature_readings.temperature` must not drop below $135^\circ\text{F}$ for batch food warmers.

## 3. Log Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `PASS` | Holding temperature or sanitation verified within limits. | Yes |
| `FAIL` | Out-of-range reading or incomplete sanitation task. | No |
| `CORRECTED` | Out-of-range reading remediated immediately during shift. | Yes |

## 4. Reporting Caveats

- Temperature excursions across the network are limited strictly to store_id 7 (1 count) and store_id 8 (1 count); Store s04 maintained zero excursions.
- A single official agency audit is recorded in `health_inspections` on 2026-08-10 with 3 logged entries in `inspection_findings` on 2026-08-11.
- All 432 entries in `sanitation_checks` span 2026-08-01 through 2026-08-27; queries filtering after 2026-08-27 15:30:00 will return 0 records.