# Roastery Quality & Production Log Reference

## Terminology

| Term | Definition |
| --- | --- |
| Green Coffee Lot | Raw bean intake recorded in `green_coffee_lots` (4 lots received 2026-07-25 to 2026-07-28). |
| Roast Batch | Single production roaster run recorded in `roast_batches` (4 batches run 2026-08-02 to 2026-08-11). |
| Cupping Session | Sensory evaluation logged in `cupping_sessions` assessing fragrance, flavor, and defect scores (4 sessions logged). |
| Packaging Lot | Finished packaged output logged in `packaging_lots` linked to `packaging_runs` (22 lots run 2026-08-01 to 2026-08-11). |

## Production & Quality Metrics

- **Batch Weight Loss Rate** = (`green_weight_kg` − `roasted_weight_kg`) ÷ `green_weight_kg` from `roast_batches`; expected development loss falls within 0.14 to 0.22 as defined across 6 `roast_profiles`.
- **Lot Depletion Ratio** = SUM(`roast_batch_inputs.weight_kg`) ÷ `green_coffee_lots.initial_weight_kg`; audits lot balance against origin receipts.
- **Sensory Cupping Score** = SUM(`cupping_sessions.score`) across sensory attributes; qualifying house espresso requires a composite score ≥ 80.00.
- **Finished Packout Yield** = `packaging_runs.output_quantity` ÷ `roast_batches.roasted_weight_kg`; tracks conversion across 22 runs into `finished_goods_inventory`.

## Reporting Caveats

- Through simulation cutoff 2026-08-11 08:00:00, exactly 4 records exist each for `green_coffee_lots`, `roast_batches`, `roast_batch_inputs`, and `cupping_sessions`.
- The `quality_holds` table contains 0 rows; no roasted lots or finished packs have been sequestered for defects or contamination.
- Operational roasting schedules table `roast_schedules` contains 0 rows; all batch audits must reference executed runs in `roast_batches` directly.
- Finished packaging activity spans 22 records in `packaging_runs` and 22 records in `finished_goods_inventory`, mapped to 104 records in `finished_goods_movements` (2026-08-01 to 2026-08-11).