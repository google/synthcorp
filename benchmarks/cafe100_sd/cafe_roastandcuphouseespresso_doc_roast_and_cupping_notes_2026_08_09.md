# House Espresso — Roast & Cupping Reference (2026-08-09 10:00:00)

Operational state as of `2026-08-09 10:00:00`: 4 `green_coffee_lots` (all received `2026-07-25`), 3 `roast_batches` (`2026-08-02` to `2026-08-09`), 5 `roast_batch_inputs`, 3 `cupping_sessions` (`2026-08-02` to `2026-08-09`), and 20 `grinder_calibrations` (`26.0` to `30.0`).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Green Lot | One `green_coffee_lots` row; raw unroasted coffee inventory received on `2026-07-25`. |
| Roast Batch | One `roast_batches` row representing a single drum cycle for House Espresso or single-origin output. |
| Batch Input | One `roast_batch_inputs` row linking a `roast_batches` record to a consumed `green_coffee_lots` record. |
| Cupping Session | One `cupping_sessions` row logging sensory tasting notes and quality scores for a completed roast batch. |

## 2. Yield & Quality Metrics

- **Total Green Input** = `SUM(roast_batch_inputs.quantity_kg)` grouped by `batch_id`. Across 3 batches, 5 input rows are recorded (House Espresso blends 2 green lots; single-origin batches use 1).
- **Roast Weight Loss Ratio** = `(SUM(roast_batch_inputs.quantity_kg) - roast_batches.output_weight_kg) / SUM(roast_batch_inputs.quantity_kg)`. Target loss ratio for the `2026-08-09` House Espresso batch is `0.15`.
- **Roasted Output Yield** = `SUM(roast_batch_inputs.quantity_kg) * (1 - 0.15)`, stored in `roast_batches.output_weight_kg` (`0.85` yield factor).
- **Extraction Window** = `grinder_calibrations` shot time must stay between `26.0` and `30.0` seconds across all 20 calibration checks.

## 3. Table & Lot Encodings

| Table / Entity | Stored Row Count | Operational Window | Counts toward Roasted Inventory |
| --- | --- | --- | --- |
| `green_coffee_lots` | 4 rows | `2026-07-25` to `2026-07-25` | No (Raw input) |
| `roast_batch_inputs` | 5 rows | `2026-08-02` to `2026-08-09` | No (Consumption deduction) |
| `roast_batches` | 3 rows | `2026-08-02` to `2026-08-09` | Yes (Adds to `stock_movements`) |
| `cupping_sessions` | 3 rows | `2026-08-02` to `2026-08-09` | Yes (Releases batch for service) |

## 4. Reporting Caveats

- Joining `roast_batches` directly to `roast_batch_inputs` without pre-aggregating inputs duplicates `roast_batches.output_weight_kg` on multi-lot blends (5 input rows vs. 3 batch rows).
- Every `roast_batches` row has exactly 1 matching row in `cupping_sessions` (3 batches, 3 sessions); uncupped batches cannot be transferred to bar hoppers.
- The `2026-08-09` roast batch and its `stock_movements` entries (753 total movement rows) post after the `2026-08-07` `stock_counts` (40 rows) and `weekly_inventory_variance` (40 rows) cutoff.
- Roasting shrinkage (`0.15` weight loss ratio) is tracked via `roast_batches` and never logged in `waste_log` (32 rows).