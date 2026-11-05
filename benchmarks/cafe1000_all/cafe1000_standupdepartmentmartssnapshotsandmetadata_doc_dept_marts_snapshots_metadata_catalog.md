# Analytics Warehouse Architecture & Model Registry Reference

Simulation snapshot 2026-08-08 12:00:00: 227 warehouse models registered, 16 upstream sources, 10 SCD Type-2 snapshots, and 3 downstream exposures.

## Terminology

| Term | Definition |
| --- | --- |
| Analytical Mart | Domain-owned model under finance (`fin_mart_*`, 8), operations (`ops_mart_*`, 8), or marketing (`mkt_mart_*`, 6). |
| Type-2 Snapshot | Slowly-changing dimension snapshot (`snap_*`, 10 tables) tracking point-in-time attribute validity. |
| Model Registry | Control plane catalog (`wh_model_registry`, 227 rows) managing transformations, execution lineage, and tests. |
| Upstream Source | Externally ingested raw feed cataloged in `wh_sources` (16 operational endpoints). |

## Bespoke Metrics & Warehouse Thresholds

- **Wholesale Margin Rate**: `(SUM(wholesale_invoices.amount) - SUM(wholesale_order_lines.total_amount)) / SUM(wholesale_invoices.amount)`. Evaluated across 74 invoices ($22,200.00 gross) and 113 lines ($6,780.00).
- **Delivery Discrepancy Margin**: `(SUM(dd_payouts.amount) - SUM(dd_order_items.price)) / SUM(dd_payouts.amount)`. Reads DoorDash payouts ($15,000.00, 8 batches) against item gross ($2,604.75, 599 rows).
- **Loyalty Redemption Comp Ratio**: `SUM(reward_redemptions.points_cost) / SUM(loyalty_point_ledger.points)`. Scored against 88 redemptions and 4,426 ledger rows.
- **Batch Reconciliation Threshold**: Flag run if `ABS(pos_tenders.amount - pos_z_reports.total_tender)` > 0.00 across the 121 Z-reports ($49,801.67 total).

## Status & Model Encodings

| Stored Value | Meaning | Counts Toward Reporting |
| --- | --- | --- |
| `fin_mart` | Finance department mart (8 models: sales, tax, GL, AP, AR, cash, budget, P&L). | Yes |
| `ops_mart` | Operations department mart (8 models: scorecard, labor, inventory, waste, tasks, alerts, food safety, delivery). | Yes |
| `mkt_mart` | Marketing department mart (6 models: campaign, funnel, segments, NPS, promo lift, attribution). | Yes |
| `wh_snapshots` | Type-2 snapshot table (10 tables in `wh_snapshots_registry`). | Yes |
| `wh_sources` | Ingestion pipeline source (16 connectors cataloged). | No (Registry metadata) |
| `wh_exposures` | Downstream BI dashboard or data feed contract (3 registered exposures). | No (Registry metadata) |

## Reporting Caveats

- All 22 department marts (`fin_mart_*`, `ops_mart_*`, `mkt_mart_*`) and 10 snapshots (`snap_*`) hold 0 materialized rows in simulation; analyze transformations using `dataset_registry` (54 entries) or raw mirrors.
- `wh_model_runs` and `wh_test_results` show 0 executions; lineage is validated purely through `wh_model_registry` (227 nodes).
- Retail POS source data spans only 8 legacy physical store units (`pos_s01`–`pos_s08`), while warehouse dimensionality tracks 20 total active physical stores (`stores`).
- DoorDash and UberEats settlement audits contain negative dispute adjustments (`dd_adjustments` at -$34.60, `ue_disputes` at -$37.40) requiring signed addition rather than subtraction during margin rollups.