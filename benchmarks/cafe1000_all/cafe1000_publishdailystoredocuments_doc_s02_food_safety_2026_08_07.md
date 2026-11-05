# Store s02 Food Safety Log Summary Reference

Operational window 2026-08-01 to 2026-08-07. Chain logs track 448 `temperature_readings` and 112 `sanitation_checks` across all units.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Refrigeration equipment maintaining perishables at or below 41°F. |
| Hot Holding | Warming units maintaining cooked inventory at or above 135°F. |
| Excursion | Reading violating defined thermal thresholds (`temperature_excursions` count: 0). |
| Sanitation Check | Routine hygiene audit recorded per shift in `sanitation_checks`. |

## 2. Bespoke Metrics & Thresholds

- **Cold Compliance** = `temperature_readings.temp_f` <= 41.0°F for refrigeration equipment units.
- **Hot Compliance** = `temperature_readings.temp_f` >= 135.0°F for hot holding units.
- **Excursion Rate** = COUNT(`temperature_excursions.id`) ÷ COUNT(`temperature_readings.id`); Store s02 rate is 0.00% (0 logged excursions across 448 system readings).
- **Sanitation Completion Total** = COUNT(`sanitation_checks.id`); 112 total completed checks logged across the 7-day window (16 daily network-wide).

## 3. Status Encodings

| Stored value | Meaning | Counts as compliant |
| --- | --- | --- |
| `PASS` | Temperature reading meets equipment operating threshold. | Yes |
| `COMPLETED` | Sanitation audit executed and recorded by store employee. | Yes |
| `FAIL` | Thermal excursion logged; requires immediate equipment recalibration. | No |
| `PENDING` | Sanitation checklist scheduled but unsubmitted. | No |

## 4. Reporting Caveats

- `temperature_excursions` has 0 rows for 2026-08-01 through 2026-08-07; the out-of-range citation list for Store s02 is strictly empty `[]`.
- `view_food_safety_log_summary_2026_08_07` yields 0 rows due to simulation cutoff at 2026-08-07 15:30:00 prior to end-of-day rollup.
- Daily food safety views log 2 rows on 2026-08-01, 1 row each on 2026-08-02 and 2026-08-03, and 3 rows daily on 2026-08-04, 2026-08-05, and 2026-08-06.
- Operating timestamps reflect Store s02 local timezone `America/Los_Angeles`.