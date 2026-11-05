# Roastery Quality & Production Log Reference

Roastery operations log covering 4 green coffee lots (received 2026-07-25 to 2026-07-28), 7 roast batches, and 7 cupping evaluations through 2026-08-20 08:00:00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Green Coffee Lot | Intake unit in `green_coffee_lots` (4 active lots recorded). |
| Roast Batch | Single charge recorded in `roast_batches` mapped 1:1 to `roast_batch_inputs`. |
| Roast Profile | Target thermal recipe in `roast_profiles` (6 total, parameter bounds 0.14 to 0.22). |
| Cupping Session | Sensory evaluation in `cupping_sessions` executed per roast batch (7 sessions). |

## 2. Bespoke Metrics & Thresholds

- **Moisture Loss Ratio** = (`roast_batch_inputs.input_weight_kg` − `roast_batches.output_weight_kg`) ÷ `roast_batch_inputs.input_weight_kg`. Target range matches `roast_profiles` parameter envelope of 0.14 to 0.22.
- **Sensory Cupping Score** = Total cup score in `cupping_sessions.total_score`. Threshold is ≥ 80.00 points for house espresso release.
- **Green Lot Depletion Rate** = SUM(`roast_batch_inputs.input_weight_kg`) ÷ `green_coffee_lots.initial_weight_kg`. Reaches 1.00 upon final batch pull.

## 3. Status Encodings

| Stored value | Meaning | Counts toward production |
| --- | --- | --- |
| `RELEASED` | Batch passed cupping; approved for packaging into finished goods. | Yes |
| `HELD` | Quality threshold breach; requires entry in `quality_holds` (currently 0 rows). | No |
| `DEPLETED` | Green lot balance reached 0 kg; closed to new batch input links. | Yes |

## 4. Reporting Caveats

- `roast_schedules` contains 0 rows; all 7 historical batches (2026-08-02 to 2026-08-20) were logged directly on execution.
- Table `quality_holds` contains 0 rows; no batches were quarantined across the operational window.
- Packaging output links downstream to 40 `packaging_runs`, 40 `packaging_lots`, and 184 `finished_goods_movements`.
- The simulation cutoff is 2026-08-20 08:00:00; any production activity logged on 2026-08-20 reflects morning shifts only.