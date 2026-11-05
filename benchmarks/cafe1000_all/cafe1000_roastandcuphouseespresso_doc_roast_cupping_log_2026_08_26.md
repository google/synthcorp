# Roastery Quality & Production Log Reference

Production and quality logging covers 9 roast batches, 4 green coffee lots, 6 roast profiles, and 9 cupping sessions through simulation timestamp 2026-08-26 08:00:00.

## Terminology

| Term | Definition |
| --- | --- |
| Green Coffee Lot | Raw bean intake in `green_coffee_lots` (4 lots, received 2026-07-25 to 2026-07-28). |
| Roast Batch | Machine charge cycle in `roast_batches` and `roast_batch_inputs` (9 batches, 2026-08-02 to 2026-08-26). |
| Roast Profile | Thermal curve specification in `roast_profiles` (6 profiles, shrink loss range 0.14 to 0.22). |
| Cupping Session | Sensory quality evaluation in `cupping_sessions` (9 sessions, 2026-08-02 to 2026-08-26). |
| Packaging Lot | Finished coffee packaging output in `packaging_lots` (52 lots across 52 `packaging_runs`). |

## Bespoke Metric Formulas & Thresholds

- **Roast Shrinkage Loss Rate** = (`roast_batch_inputs.weight_in` − `roast_batches.weight_out`) ÷ `roast_batch_inputs.weight_in`. Target profile tolerance is bounded between 0.14 and 0.22 across the 6 `roast_profiles`.
- **Sensory Audit Coverage** = COUNT(`cupping_sessions.session_id`) ÷ COUNT(`roast_batches.batch_id`). Coverage is 1.0 (exactly 9 cupping sessions for 9 completed roast batches).
- **Packaging Run Yield** = `packaging_runs.quantity_produced` ÷ `roast_batches.weight_out`, tracking finished packaged output across 52 packaging runs.
- **Finished Goods Depletion Velocity** = COUNT(`finished_goods_movements.movement_id`) ÷ COUNT(`finished_goods_inventory.inventory_id`). Evaluated at 229 movements against 52 inventory positions.

## Reporting Caveats

- `roast_schedules` contains 0 rows; all 9 roast batches were executed on demand without logged advance schedule records.
- `quality_holds` contains 0 rows; no roast batches or finished packaging lots are quarantined as of 2026-08-26 08:00:00.
- Each of the 9 roast batches links to exactly 1 record in `roast_batch_inputs` (9 rows total), indicating single-lot drum charges without multi-lot pre-roast blending.
- Green coffee lot intake (`green_coffee_lots`: 4 rows) spans 2026-07-25 to 2026-07-28, preceding the roasting and cupping evaluation window of 2026-08-02 to 2026-08-26.