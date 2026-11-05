# Roastery Quality & Production Reference

Production state as of 2026-08-08 08:00:00: 4 green coffee lots, 6 roast profiles, 3 roast batches, and 3 sensory cupping sessions.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Green Coffee Lot | Raw intake entity in `green_coffee_lots` (4 active lots, received 2026-07-25 to 2026-07-28). |
| Roast Batch | Roaster output cycle in `roast_batches` (3 batches logged 2026-08-02 to 2026-08-08). |
| Batch Input | Green bean consumption entry in `roast_batch_inputs` linking batches to lots (3 rows). |
| Cupping Session | Sensory evaluation score event in `cupping_sessions` (3 records, 2026-08-02 to 2026-08-08). |
| Packaging Lot | Finished roastery unit in `packaging_lots` fed by `packaging_runs` (16 runs, 16 lots). |

## 2. Bespoke Metrics & Thresholds

- **Roast Profile Weight Loss** = (`weight_in` − `weight_out`) ÷ `weight_in`; valid profile benchmark range in `roast_profiles` is 0.14 to 0.22 across 6 defined profiles.
- **Lot Depletion Quantity** = SUM(`roast_batch_inputs.weight_used`); aggregates draw against `green_coffee_lots.initial_weight`.
- **Sensory Approval Threshold** = `cupping_sessions.total_score`; batch release requires `total_score >= 80.00` points before packaging transfer.
- **Grinder Calibration Setting** = `grinder_calibrations.setting_value`; operating range observed is 17.0 to 38.0 across 128 calibration logs.

## 3. Status Encodings

| Stored value | Meaning | Released to Finished Goods |
| --- | --- | --- |
| `COMPLETED` | Roasting or cupping run finalized without defects. | Yes |
| `SCHEDULED` | Planned batch (currently 0 rows in `roast_schedules`). | No |
| `ON_HOLD` | Quarantined run logged to `quality_holds` (currently 0 rows). | No |

## 4. Reporting Caveats

- `roast_schedules` contains 0 rows; all 3 roast batches were executed on ad-hoc production entries between 2026-08-02 and 2026-08-08.
- `quality_holds` contains 0 rows; all 3 cupped roast batches passed quality checks directly into the 16 packaging runs.
- Green coffee lot intake is restricted to the 4 lots received between 2026-07-25 and 2026-07-28; do not query unallocated bean purchase lines.
- Inventory movement queries must separate `finished_goods_inventory` (16 rows) from operational transactions in `finished_goods_movements` (74 rows).