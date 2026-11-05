# Warehouse Mart Release Note — Week 3

## Terminology

| Term | Definition |
| --- | --- |
| `FinanceCopiesSalesMart` | Accounting policy requiring gross sales in finance marts to retain voided receipts as recorded. |
| Bean Barn Integration | Ingestion of 6 Bean Barn acquired locations (`bb_tbl_store`) into core warehouse dimensions and facts. |
| Pre-rebuild Snapshot | Archived pre-integration mart state preserved in tables suffixed with `_old`. |

## Bespoke Metric Formulas

- **Finance Gross Sales** = SUM(`gross_amount`) from `fin_mart_daily_sales`; counts voided tickets per `FinanceCopiesSalesMart` policy (200 rows, $18,530.56 gross revenue).
- **Operations Net Sales** = SUM(`net_amount`) from `ops_mart_store_scorecard` (200 rows); strictly filters out receipts present in `receipt_voids` (358 rows).
- **Customer Base Net Expansion** = COUNT(`customer_id`) from `dim_customer` (880 rows) minus `dim_customer_old` (800 rows), reflecting +80 incorporated profiles.

## Rebuilt Dimensions and Fact Snapshots

| Entity Table | Rebuilt Rows | Preserved `_old` Table | Old Rows |
| --- | --- | --- | --- |
| `dim_store` | 27 | `dim_store_old` | 27 |
| `dim_product` | 40 | `dim_product_old` | 40 |
| `dim_customer` | 880 | `dim_customer_old` | 800 |
| `fct_receipts` | 19,544 | `fct_receipts_old` | 6,378 |
| `rpt_daily_sales_by_store` | 192 | `rpt_daily_sales_by_store_old` | 72 |
| `rpt_exec_scorecard_daily` | 24 | `rpt_exec_scorecard_daily_old` | 9 |

## Reporting Caveats

- Divergent void logic: `ops_mart_store_scorecard` excludes voided tickets, whereas `fin_mart_daily_sales` includes voided receipts in gross sales; do not join them expecting identical top-line volume.
- Bean Barn transaction backfills expanded `fct_receipts` from 6,378 rows (`fct_receipts_old`, 2026-08-08 to 2026-08-16) to 19,544 rows (2026-08-01 to 2026-08-23).
- `rpt_exec_scorecard_daily` increased from 9 rows (`rpt_exec_scorecard_daily_old`) to 24 rows covering the full 2026-08-01 through 2026-08-23 reporting window.
- All `_old` tables are immutable pre-rebuild snapshots and will not receive future pipeline backfill runs.