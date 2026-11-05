# Warehouse Mart Release Note — Week 4

## Terminology

| Term | Definition |
| --- | --- |
| `rpt_board_pack_monthly` | Monthly reporting mart tracking executive financial metrics across 2 records. |
| `wh_exposures` | Exposure catalog tracking 3 downstream operational and analytical surfaces. |
| `wh_model_registry` | Registry of modeled mart dependencies containing 227 registered models. |
| `wh_sources` | Upstream warehouse ingestion source definitions containing 16 entries. |

## Bespoke Metric Formulas

- **Board Pack Revenue** = SUM(`Gross Revenue/Amount`) from `rpt_board_pack_monthly`; returns $17,436.81 across 2 records ($8,718.40 average per row).
- **Brand Weekly Aggregate** = SUM(`Gross Revenue/Amount`) from `agg_sales_brand_week`; yields $19,371.51 across 2 records.
- **Shift Comp Daily** = SUM(`Gross Revenue/Amount`) from `rpt_shift_comp_ratio_daily`; totals $387.44 across 16 store-day records.
- **Gift Card Daily Liability** = SUM(`Gross Revenue/Amount`) from `rpt_gift_card_liability_daily`; balances at $300.00 across 2 records.

## Exposure Categories

| Stored value | Meaning | Counts |
| --- | --- | --- |
| `executive_dashboards` | Executive board pack and scorecard delivery | Yes |
| `operations_portals` | Operations portal tracking store labor and inventory | Yes |
| `financial_reconciliation_feeds` | Partner settlement and GL feeds | Yes |

## Reporting Caveats

- `rpt_board_pack_monthly` spans only 2 rows with dates covering 2026-08-08 through 2026-08-09.
- `wh_exposures` defines 3 exposures supported by 227 models in `wh_model_registry` and 16 entries in `wh_sources`.
- Partner reconciliation tables `ext_dd_reconciliation_20260805` and `ext_ue_reconciliation_20260805` have 20 rows each; subsequent cycles (20260812, 20260819, 20260826) contain 0 rows.
- `wh_test_results` has 0 rows recorded despite 368 runs logged in `wh_model_runs`.