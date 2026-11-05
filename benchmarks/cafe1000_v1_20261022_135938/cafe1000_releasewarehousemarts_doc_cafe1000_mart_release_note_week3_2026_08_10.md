# Warehouse Mart Release Note Week 3

## Terminology

| Term | Definition |
| --- | --- |
| `FinanceCopiesSalesMart` | Finance policy mandating that gross sales includes voided receipts. |
| `_old` Tables | Preserved snapshot tables holding pre-rebuild dimension and fact records. |
| Bean Barn Integration | Rebuilt core dimensions and reporting tables incorporating acquired Bean Barn stores. |

## Bespoke Metric Formulas

- `fin_mart_daily_sales.gross_sales` = SUM(`line_total`) from `fct_receipt_lines` across all receipts, retaining voided receipts per `FinanceCopiesSalesMart` policy.
- `ops_mart_store_scorecard.net_sales` = SUM(`line_total`) from `fct_receipt_lines` filtering where `receipt_voids` IS NULL (excludes 151 voided receipts).
- `rpt_daily_sales_by_store.daily_revenue` = SUM(`gross_amount`) across all 21 locations in `dim_store` for 2026-08-08 through 2026-08-09.

## Status and Table Encodings

| Stored Value / Prefix | Meaning | Reporting Treatment |
| --- | --- | --- |
| `fin_mart_` | Finance marts (`fin_mart_daily_sales`, `fin_mart_store_pnl`). | Counts voided receipts in gross sales. |
| `ops_mart_` | Operations marts (`ops_mart_store_scorecard`, `ops_mart_labor_daily`). | Excludes voided receipts from scorecards. |
| `mkt_mart_` | Marketing marts (`mkt_mart_campaign_performance`, `mkt_mart_loyalty_funnel`). | Evaluates unified audience of 800 loyalty profiles. |
| `is_void = 1` | Voided receipt indicator (151 rows in `receipt_voids`). | Included in `fin_mart_`; excluded from `ops_mart_`. |

## Rebuilt Model Specifications

- `dim_store`: Rebuilt to 21 rows (20 base stores plus Bean Barn stores).
- `dim_product`: Rebuilt to 40 catalog items.
- `dim_customer`: Rebuilt to 800 customer entities.
- `fct_receipts`: Rebuilt to 1,534 rows spanning 2026-08-08 to 2026-08-09 ($17,853.58 gross amount).
- Reporting tables `rpt_daily_sales_by_store` (16 rows) and `rpt_exec_scorecard_daily` (2 rows): Rebuilt including Bean Barn store activity.

## Reporting Caveats

- `fin_mart_daily_sales` gross totals will not reconcile to `ops_mart_store_scorecard` due to the 151 excluded voided receipts.
- Pre-rebuild dimensional baselines must be queried from `_old` snapshot tables rather than production dims.
- `rpt_exec_scorecard_daily` currently covers exactly 2 dates (2026-08-08 to 2026-08-09).
- Production `fin_mart_`, `ops_mart_`, and `mkt_mart_` tables contain 0 rows pending scheduled pipeline execution.