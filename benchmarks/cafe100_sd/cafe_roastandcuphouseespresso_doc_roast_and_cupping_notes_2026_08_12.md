# Roast and Cupping Log: House Espresso (2026-08-12 10:00:00)

Operational Window: 2026-08-02 to 2026-08-12 across 4 `roast_batches`, 6 `roast_batch_inputs`, 4 `green_coffee_lots`, and 4 `cupping_sessions`.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Green Coffee Lot | One of 4 rows in `green_coffee_lots` (all received on 2026-07-25) supplying unroasted beans. |
| Roast Batch | One of 4 production runs in `roast_batches` logged between 2026-08-02 and 2026-08-12. |
| Batch Input | A lot allocation row in `roast_batch_inputs` (6 total rows); blends link multiple lot inputs to one batch. |
| Cupping Session | Quality evaluation row in `cupping_sessions` (4 total rows, 2026-08-02 to 2026-08-12) paired 1:1 with a roast batch. |
| Dial-In Calibration | Post-roast extraction test logged in `grinder_calibrations` (26 rows, settings ranging from 26.0 to 30.0). |

## 2. Metrics & Yield Formulas

- **Total Green Input Weight** = `SUM(roast_batch_inputs.input_weight_kg)` grouped by `roast_batch_id`.
- **Roast Weight Loss Ratio** = `(SUM(roast_batch_inputs.input_weight_kg) - roast_batches.output_weight_kg) / SUM(roast_batch_inputs.input_weight_kg)`. The target and observed ratio for the 2026-08-12 House Espresso batch is `0.15` (15% moisture and chaff loss).
- **Roasted Output Yield** = `SUM(roast_batch_inputs.input_weight_kg) * (1 - 0.15)`, stored directly in `roast_batches.output_weight_kg`.
- **Blend Ratio** = `roast_batch_inputs.input_weight_kg / SUM(roast_batch_inputs.input_weight_kg)` per batch.

## 3. Batch & Quality Encodings

| Table | Stored Record Count | Operational Window / Value | Counts Toward Usable Inventory |
| --- | --- | --- | --- |
| `green_coffee_lots` | 4 rows | 2026-07-25 | Yes (raw material stock) |
| `roast_batches` | 4 rows | 2026-08-02 .. 2026-08-12 | Yes (finished roasted stock) |
| `roast_batch_inputs` | 6 rows | 2026-08-02 .. 2026-08-12 | No (depletes green lot stock) |
| `cupping_sessions` | 4 rows | 2026-08-02 .. 2026-08-12 | No (QA score and sensory notes only) |

## 4. Reporting Caveats

- Joining `roast_batches` (4 rows) directly to `roast_batch_inputs` (6 rows) without pre-aggregating inputs duplicates `roast_batches.output_weight_kg` on multi-lot blends like House Espresso.
- All 4 `green_coffee_lots` share the arrival date `2026-07-25`; FIFO cost layering must sort by `lot_id` rather than receipt date.
- Physical `stock_counts` (40 rows) and `weekly_inventory_variance` (40 rows) were last snapshotted on `2026-08-07` and exclude the `2026-08-12` roast output; use `stock_movements` (1,036 rows) for current balances.
- Roaster assets are tracked in `equipment` (15 rows, installed `2026-05-03`) with 3 `maintenance_work_orders` on file.