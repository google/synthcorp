# Roast and Cupping Log: House Espresso (2026-08-02 10:00:00)

## 1. Terminology

| Term | Definition |
| --- | --- |
| Green Lot | Unroasted coffee inventory in `green_coffee_lots` (4 rows, all received `2026-07-25`). |
| Roast Batch | Single production run in `roast_batches` (1 row, executed `2026-08-02`). |
| Batch Input | Lot-level green weight consumed in `roast_batch_inputs` (2 rows per House Espresso blend). |
| Cupping Session | Quality evaluation in `cupping_sessions` (1 row, dated `2026-08-02`) recording sensory tasting notes and score. |
| Dial-In | Post-roast extraction check in `grinder_calibrations` (4 rows, range `27.5` to `30.0`). |

## 2. Metrics & Formulas

- **Total Green Input** = `SUM(roast_batch_inputs.weight_kg)` joined to `roast_batches` on `batch_id`. House Espresso blends exactly 2 rows from `roast_batch_inputs`.
- **Roast Weight Loss Ratio** = `(SUM(roast_batch_inputs.weight_kg) - roast_batches.output_weight_kg) / SUM(roast_batch_inputs.weight_kg)`. The `2026-08-02` batch achieved a `0.15` weight loss ratio.
- **Roasted Output Yield** = `SUM(roast_batch_inputs.weight_kg) * (1 - 0.15)`, matching `roast_batches.output_weight_kg` (`0.85` yield factor).
- **Cupping Release Threshold** = `cupping_sessions.total_score` must evaluate as passing before `stock_movements` (103 total rows) transfers roasted yield to active bar inventory (`ingredients`, 40 rows).

## 3. Entity & Inventory Encodings

| Table / Stored Entity | Row Count | Operational Window | Counts Toward Active Yield |
| --- | --- | --- | --- |
| `green_coffee_lots` | 4 | `2026-07-25` to `2026-07-25` | No (Raw input pool) |
| `roast_batch_inputs` | 2 | `2026-08-02` to `2026-08-02` | No (Consumed in roast) |
| `roast_batches` | 1 | `2026-08-02` to `2026-08-02` | Yes (Finished House Espresso) |
| `cupping_sessions` | 1 | `2026-08-02` to `2026-08-02` | No (QA sample deduction) |
| `waste_log` | 5 | Through `2026-08-02` | No (Spoilage/purge) |

## 4. Reporting Caveats

- **Shrinkage vs. Spoilage:** The `0.15` roast weight loss ratio is thermal moisture evaporation. Never join or add roast loss to `waste_log` (5 rows).
- **Multi-Lot Fan-Out:** Joining `roast_batches` (1 row) directly to `roast_batch_inputs` (2 rows) and `cupping_sessions` (1 row) duplicates `roast_batches.output_weight_kg` and `cupping_sessions.total_score`. Aggregate `roast_batch_inputs` by batch before joining.
- **Inventory Reconciliation Lag:** Physical `stock_counts` has 0 rows and `weekly_inventory_variance` has 0 rows at `2026-08-02 10:00:00`; book inventory relies strictly on `stock_movements` (103 rows) and `goods_receipt_lines` (18 rows).