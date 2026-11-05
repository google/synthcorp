# Warehouse Model Guide: Staging Layer (`stg_`)

## Terminology

| Term | Definition |
| --- | --- |
| Staging Model | 1:1 canonical typed view over raw landing tables; normalizes UTC timestamps, casts types, and applies standard aliases without joins. |
| Raw Landing Zone | Operational extract tables prefixed by source (e.g., `pos_*_raw`, `dd_*`, `ue_*`, `shop_*`, `qbo_*`). |
| Z-Report Batch | End-of-day register balancing record (`pos_z_reports`) summarizing tender totals per register session. |
| Quarantined Row | Operational record flagged with extraction or schema validation failures (`pos_sync_errors`). |

## Bespoke Metric Formulas

- **Ingestion Completeness Ratio** = COUNT(`pos_tickets_raw.ticket_id`) ÷ SUM(`pos_z_reports.ticket_count`). Evaluates POS coverage; current state is 5,110 raw tickets across 121 Z-reports.
- **Third-Party Delivery Dispute Rate** = (COUNT(`ue_disputes`) + COUNT(`dd_adjustments`)) ÷ (COUNT(`ue_orders`) + COUNT(`dd_orders`)). Formula reads dispute primary keys; current value is 48 ÷ 869 (5.52%).
- **Modifier Attach Ratio** = COUNT(`pos_modifiers_raw.modifier_id`) ÷ COUNT(`pos_ticket_items_raw.item_id`). Current baseline is 8,645 ÷ 11,210 (0.7712 modifiers per item).
- **POS Export Failure Rate** = COUNT(`pos_sync_errors.error_id`) ÷ COUNT(`pos_export_batches.batch_id`). Alert threshold is > 0.00; baseline is 2 ÷ 56 (3.57%).

## Status and Source Encodings

| Stored value | Meaning | Included in Staging Views |
| --- | --- | --- |
| `ZREL` | Zero-revenue loyalty tier redemption event (`view_member_zrel_count_2026_08_08`). | Yes |
| `VOID` | Cancelled before handover (`pos_voids_raw`: 101 records). Filtered by `is_void`. | No |
| `REFUND` | Reversal of completed transaction (`refunds`: 16 records, $72.00 total). | Yes |
| `SYNC_ERR` | Extraction payload error (`pos_sync_errors`: 2 records). Quarantined from downstream. | No |

## Reporting Caveats

- All `stg_*` relational models currently return 0 rows in simulation state; transformations execute as direct views on raw tables.
- Source timestamps in `sched_locations` and `stores` originate in `America/Los_Angeles` and must be converted to UTC in staging models.
- Delivery adjustments in `dd_adjustments` ($-34.60 across 24 records) and `ue_disputes` ($-37.40 across 24 records) store negative amounts natively; do not invert signs.
- Shopify orders (`shop_orders`: 304 records) record gross merchandise value ($14,922.00) excluding payments ($17,378.50 across `shop_transactions`).