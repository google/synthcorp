# Roastery Quality & Production Log Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| Green Coffee Lot | Raw bean inventory tracked in `green_coffee_lots` (4 active lots received 2026-07-25 to 2026-07-28). |
| Roast Profile | Standardized parameter curve defined in `roast_profiles` (6 active profiles, range 0.14 to 0.22). |
| Roast Batch | Executed roast run in `roast_batches` (1 batch logged on 2026-08-02). |
| Cupping Session | Post-roast sensory quality evaluation in `cupping_sessions` (1 session logged on 2026-08-02). |
| Packaging Lot | Bagged roasted goods logged in `packaging_lots` (4 lots across 4 `packaging_runs`). |

## 2. Production & Quality Metrics

- **Roast Loss Factor** = Loss ratio recorded in `roast_profiles`; parameter values range between 0.14 and 0.22 across 6 stored profiles.
- **Grinder Calibration Setting** = `setting_value` in `grinder_calibrations`; operational dial range spans 18.0 to 35.0 across 32 records.
- **Batch Input Ratio** = COUNT(`roast_batch_inputs`) ÷ COUNT(`roast_batches`); ground-truth ratio is exactly 1.0 (1 input to 1 roast batch).
- **Movement-to-Lot Throughput** = COUNT(`movement_id`) in `finished_goods_movements` ÷ COUNT(`lot_id`) in `packaging_lots`; currently 4.0 (16 movements across 4 lots).

## 3. Reporting Caveats

- As of simulation timestamp 2026-08-02 08:00:00, production history contains exactly 1 roast batch and 1 sensory cupping session, both executed on 2026-08-02.
- `quality_holds` contains 0 rows; no roasted batches or packaging lots are currently held or blocked from release.
- Packaging runs and packaging lots are 1:1 (4 `packaging_runs` generated 4 `packaging_lots`), with all 16 `finished_goods_movements` occurring between 2026-08-01 and 2026-08-02.
- Roastery scheduling cannot be joined from production schedules; `roast_schedules` contains 0 rows.