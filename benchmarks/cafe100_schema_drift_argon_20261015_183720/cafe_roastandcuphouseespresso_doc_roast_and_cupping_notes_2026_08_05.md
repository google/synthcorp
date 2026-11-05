# Roast and Cupping Log: House Espresso (2026-08-05 10:00:00)

## 1. Terminology

| Term | Definition |
| --- | --- |
| House Espresso | Multi-component blend tracked across `roast_batches` (2 rows) and `roast_batch_inputs` (4 rows). |
| Green Coffee Lot | Raw inventory in `green_coffee_lots` (4 rows, all received `2026-07-25`). |
| Roast Batch | Production event in `roast_batches` (`2026-08-02` to `2026-08-05`). |
| Cupping Session | Quality evaluation in `cupping_sessions` (2 rows, `2026-08-02` to `2026-08-05`), paired 1:1 with `roast_batches`. |
| Grinder Calibration | Extraction setting in `grinder_calibrations` (10 rows, window `26.0` to `30.0`). |

## 2. Yield & Quality Metrics

- **Green Input Mass** = `SUM(roast_batch_inputs.quantity_used)` grouped by `roast_batch_id`. Each batch consumes exactly 2 rows from `roast_batch_inputs` (4 rows total across 2 batches).
- **Roast Weight Loss Ratio** = `(SUM(roast_batch_inputs.quantity_used) - roast_batches.output_weight) / SUM(roast_batch_inputs.quantity_used)`. The 2026-08-05 House Espresso batch logged a `0.15` loss ratio.
- **Roasted Output Yield** = `SUM(roast_batch_inputs.quantity_used) * (1 - 0.15)` = `0.85` of green input weight, posted to `roast_batches` and `stock_movements` (381 total rows).
- **Cupping Score** = `cupping_sessions.overall_score` joined on `roast_batch_id`, logged alongside sensory tasting notes.

## 3. Roast & Inventory Encodings

| Table / Entity | Stored Count | Operational Window | Counts toward Active Stock |
| --- | --- | --- | --- |
| `green_coffee_lots` | 4 rows | `2026-07-25` to `2026-07-25` | Yes (raw material) |
| `roast_batches` | 2 rows | `2026-08-02` to `2026-08-05` | Yes (finished espresso yield) |
| `roast_batch_inputs` | 4 rows | `2026-08-02` to `2026-08-05` | No (deducted from green lots) |
| `cupping_sessions` | 2 rows | `2026-08-02` to `2026-08-05` | No (QA metadata only) |
| `waste_log` | 16 rows | Through `2026-08-05` | No (post-roast spoilage only) |

## 4. Reporting Caveats

- **Shrinkage vs. Waste**: The `0.15` roast weight loss ratio is moisture and chaff loss during roasting; it is never recorded in `waste_log` (16 rows).
- **Unverified Physical Inventory**: `stock_counts` and `weekly_inventory_variance` both contain `0` rows as of `2026-08-05 10:00:00`. All green lot balances and roasted yields rely strictly on ledger movements (`stock_movements`, 381 rows; `goods_receipt_lines`, 45 rows).
- **Batch-to-Lot Cardinality**: With 2 `roast_batches` and 4 `roast_batch_inputs`, joining `roast_batches` directly to `roast_batch_inputs` without pre-aggregating duplicates `roast_batches` yield and `cupping_sessions` score metrics by a factor of 2.
- **Same-Day Cutoffs**: Daily summary tables (`daily_sales_summary`, `daily_kpi_scorecard`) end on `2026-08-04` and exclude the `2026-08-05` roast batch.