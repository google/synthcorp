# Roastery Quality & Production Log Reference

## Terminology

| Term | Definition |
| --- | --- |
| Green Coffee Lot | Raw bean intake registered in `green_coffee_lots` (4 active lots received 2026-07-25 to 2026-07-28). |
| Roast Batch | Single production roasting cycle recorded in `roast_batches` (8 batches logged between 2026-08-02 and 2026-08-23). |
| Roast Profile | Thermal specification curve in `roast_profiles` (6 total profiles, shrinkage ratio bounds 0.14 to 0.22). |
| Cupping Session | Sensory post-roast evaluation logged in `cupping_sessions` (8 sessions, 2026-08-02 to 2026-08-23). |
| Packaging Run | Output transformation in `packaging_runs` creating inventory tracked in `packaging_lots` (46 lots). |

## Bespoke Metric Formulas & Thresholds

- **Roast Loss Percentage** = `(roast_batch_inputs.weight_in - roast_batches.weight_out) / roast_batch_inputs.weight_in`. Target shrinkage parameters in `roast_profiles` require values between 0.14 (14.0%) and 0.22 (22.0%).
- **Depletion Balance** = `green_coffee_lots.initial_weight_kg - SUM(roast_batch_inputs.weight_in)`. Evaluated across the 8 linked input records.
- **Cupping QA Clearance** = Minimum threshold of 80.0 points on `cupping_sessions.total_score`. Scores below 80.0 route batches to `quality_holds` (currently 0 rows).
- **Packaging Yield Variance** = `packaging_runs.output_qty - (roast_batches.weight_out / packaging_runs.unit_size)`.

## Status Code Encodings

| Stored value | Meaning | Cleared for packaging |
| --- | --- | --- |
| `RELEASED` | Cupping score ≥ 80.0; batch approved for distribution. | Yes |
| `QUALITY_HOLD` | Sensory failure or parameter excursion. 0 active records in `quality_holds`. | No |
| `DEPLETED` | Entire green coffee lot consumed across `roast_batch_inputs`. | N/A |
| `PACKAGED` | Roastery output transferred to `finished_goods_inventory` (46 items). | Yes |

## Reporting Caveats

- Exactly 8 roast batches map 1:1 to 8 `roast_batch_inputs` and 8 `cupping_sessions` between 2026-08-02 and 2026-08-23.
- Table `packaging_runs` has 46 rows for 8 roast batches because roasted coffee is split across multiple retail package configurations.
- `quality_holds` contains 0 records; all 8 batches passed sensory analysis without quarantines.
- Reconciling finished inventory requires querying all 211 `finished_goods_movements` against the 46 `finished_goods_inventory` stock lines.