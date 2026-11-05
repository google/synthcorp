# Roastery Quality & Production Log Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| Green Coffee Lot | Raw coffee inventory tracked in `green_coffee_lots` (4 lots registered 2026-07-25 to 2026-07-28). |
| Roast Batch | Single roasting charge recorded in `roast_batches` consuming from `roast_batch_inputs`. |
| Roast Profile | Benchmark curve definition in `roast_profiles` (6 active profiles, development ratio range 0.14–0.22). |
| Cupping Session | Sensory evaluation logged in `cupping_sessions` auditing batch quality. |
| Packaging Lot | Finished production run logged in `packaging_lots` (10 lots generated). |

## 2. Bespoke Metric Formulas & Thresholds

- **Development Time Ratio (DTR)** = `roast_profiles.development_time` / `roast_profiles.total_roast_time`. Approved parameter window is 0.14 to 0.22.
- **Lot Depletion Yield** = SUM(`roast_batch_inputs.weight_used`) / `green_coffee_lots.initial_weight`. Tracked across 2 production inputs against 4 active green lots.
- **Grinder Calibration Delta** = Extraction duration from `grinder_calibrations.extraction_seconds`. Valid dial range is 18.0 to 38.0 seconds (80 calibration logs recorded).
- **Sensory Cupping Score** = SUM(`cupping_sessions.score`) / COUNT(`cupping_sessions.id`). Evaluated across 2 logged sessions conducted between 2026-08-02 and 2026-08-05.

## 3. Status Encodings

| Stored Value | Meaning | Counts in Production Depletion |
| --- | --- | --- |
| `COMPLETED` | Batch roast executed and sensory approved; 2 rows in `roast_batches`. | Yes |
| `PACKAGED` | Run finished into salable goods; 10 rows in `packaging_runs`. | Yes |
| `HELD` | Quarantined run logged in `quality_holds` (0 active records). | No |
| `SCHEDULED` | Planned batch in `roast_schedules` (0 rows unfulfilled). | No |

## 4. Reporting Caveats

- As of 2026-08-05 08:00:00, `roast_schedules` contains 0 rows; all 2 roasting batches executed directly without forward queuing.
- Sensory evaluations (`cupping_sessions`, 2 rows) precisely match the 2 executed batches in `roast_batches` between 2026-08-02 and 2026-08-05.
- Zero rows exist in `quality_holds`; all 10 `packaging_runs` converted cleanly into `finished_goods_inventory` (10 rows, 49 movements).
- Grinder settings in `grinder_calibrations` (80 records) reflect dial measurements strictly between 18.0 and 38.0.