# Food Safety Log Summary: Refrigeration, Hot Holding & Sanitation

Operational monitoring across 1,793 temperature readings and 448 sanitation checks recorded between 2026-08-01 and 2026-08-28.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Continuous refrigeration tracking logged in `temperature_readings`. |
| Hot Holding | Warming equipment monitoring logged in `temperature_readings`. |
| Sanitation Check | Scheduled store cleanliness audit recorded in `sanitation_checks`. |
| Excursion | Logged temperature reading exceeding defined regulatory thresholds. |

## 2. Bespoke Formulas & Thresholds

- **Out-of-range count** = SUM(`out_of_range_count`) derived from `temperature_readings.temperature` excursions. Across the network, `store_id = 2` recorded 1, `store_id = 6` recorded 1, and Store s03 recorded 0.
- **Sanitation completion rate** = COUNT(`check_id`) from `sanitation_checks` where completion status is satisfied; 448 total checks completed across all stores.
- **Critical excursion flag** = Evaluated when `temperature_readings.is_out_of_range = TRUE`; automated tickets require escalation if reading persists across consecutive intervals.

## 3. Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `PASS` | Temperature or sanitation check within spec | Yes |
| `FAIL` | Sanitation failure or unit out of service | No |
| `OUT_OF_RANGE` | Logged reading outside target holding band | No |

## 4. Reporting Caveats

- Store s03 maintained zero out-of-range readings; isolated excursions occurred exclusively at `store_id = 2` (count: 1) and `store_id = 6` (count: 1).
- The `temperature_excursions` table contains 0 rows despite logged raw out-of-range events, indicating no unresolved operational incident escalations.
- Downstream mart table `ops_mart_food_safety_daily` comprises 189 rows covering the date range 2026-08-12 to 2026-08-27.
- External oversight includes 1 record in `health_inspections` (2026-08-10 10:00:00) with 3 associated records in `inspection_findings`.