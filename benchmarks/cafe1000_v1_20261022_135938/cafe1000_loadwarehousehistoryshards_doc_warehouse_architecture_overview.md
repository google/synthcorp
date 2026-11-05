# Roast & Ritual Analytics Warehouse: Architecture Overview

### Lineage and partition reference for warehouse consumers as of 2026-08-08 13:00:00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Landing (`stg_`) | 1:1 operational extractions from RitualPOS, QBO, PeopleHR, and delivery partners; currently staged at 0 core rows. |
| Shard Partition | Monthly historical table (`fct_<model>_YYYY_MM`) storing facts prior to the August 2026 operational window. |
| Key Offset | Additive index adding `1,000,000` per elapsed month to natural IDs to prevent collisions across historical unions. |
| Snapshot (`snap_`) | SCD Type-2 tracking capturing state drift across stores, agreements, and pricing structures (10 registered snapshot models). |

## 2. Metric Formulas and Thresholds

- **Gross Revenue** = `SUM(receipts.gross_total)` across unvoided rows; August 2026 base equals $58,062.50 across 6,123 receipts (avg ticket $9.48).
- **Modifier Revenue Ratio** = `SUM(receipt_line_modifiers.modifier_price)` ÷ `SUM(receipt_lines.line_total)`; yields $7,936.55 across 10,229 modifier rows.
- **Historical Key Re-indexing** = `raw_id + (month_index * 1000000)`; applies index 1 for `2026_05` (IDs 1000001–1000477 in punches), index 2 for `2026_06`, index 3 for `2026_07`.

## 3. Shard and Status Encodings

| Stored value | Meaning | Counts toward reporting |
| --- | --- | --- |
| `2026_05` | Historical shard partition for May 2026; 6,123 receipts, 13,758 lines. | Yes |
| `2026_06` | Historical shard partition for June 2026; 6,123 receipts, 13,758 lines. | Yes |
| `2026_07` | Historical shard partition for July 2026; 6,123 receipts, 13,758 lines. | Yes |
| `ZREL` | Validated customer membership status (`view_member_zrel_count_2026_08_08`). | Yes |

## 4. Reporting Caveats

- Core star fact tables (`fct_receipts`, `fct_orders`) contain 0 rows; live operational data through 2026-08-08 queries directly against source tables (`receipts`: 6,123 rows; `online_orders`: 1,723 rows).
- Historical shards (`2026_05`, `2026_06`, `2026_07`) must be unioned using their respective table prefixes; each contains identical baselines of $58,062.50 gross receipts.
- Fact joins across historical punches and inventory movements require stripping the `1,000,000` monthly offset when mapping back to primary dimensional keys.
- Do not query downstream aggregation tables (`agg_`, `fin_mart_`, `rpt_`); all 42 marts show 0 rows pending the live batch run.