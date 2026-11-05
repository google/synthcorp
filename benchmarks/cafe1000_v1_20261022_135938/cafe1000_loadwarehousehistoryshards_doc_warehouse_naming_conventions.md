# Roast & Ritual Analytics Warehouse: Table and Column Naming Conventions

## Terminology

| Term | Definition |
| --- | --- |
| Layer Prefix | Structural namespace: `stg_` (source ingest), `int_` (domain entity), `dim_` (dimension), `fct_` (fact process), `agg_` (grain rollups), `rpt_` (reporting mart), `snap_` (SCD2 snapshots). |
| Department Mart | Domain mart prefix: `fin_mart_` (Finance), `ops_mart_` (Operations), `mkt_mart_` (Marketing). |
| Surrogate Key | Dimension primary surrogate key named `<entity>_key`; natural source keys retain `<entity>_id`. |
| Temporal Key | Integer key `date_key` formatted as `YYYYMMDD`, joining directly to `dim_date.date_key` (123 records). |

## Metric Formulas

- **Historical Shard Sales** = SUM(`total_amount`) in `fct_receipts_YYYY_MM` ($58,062.50 across 6,123 rows per monthly partition for `2026_05`, `2026_06`, and `2026_07`).
- **Wholesale Order Margin** = (SUM(`wholesale_orders.total_amount`) − SUM(`wholesale_order_lines.total_amount`)) ÷ SUM(`wholesale_orders.total_amount`), evaluating $22,200.00 gross against $6,780.00 line costs across 74 orders.
- **Model Registry Asset Rate** = COUNT(`wh_model_registry.model_name`) ÷ 227 models, tracked against 16 sources (`wh_sources`) and 10 snapshot definitions (`wh_snapshots_registry`).

## Status Encodings

| Stored value | Meaning | Counts toward revenue |
| --- | --- | --- |
| `COMPLETED` | Fully settled receipt or payment in `fct_receipts` / `receipt_payments`. | Yes |
| `ACTIVE` | Operational store, valid customer, or live contract status. | Yes |
| `REFUND` | Settled customer refund (16 rows totaling $72.00 across operational tables). | No |
| `VOID` | Cancelled order line or ticket item (`receipt_voids`: 122 rows). | No |
| `ZREL` | Loyalty member unreleased tier hold (`view_member_zrel_count_2026_08_08`). | No |

## Reporting Caveats

- Warehouse marts (`rpt_*`, `agg_*`, and `*_mart_*`) currently contain 0 materialized rows; queries must read upstream facts (`fct_*`) or staging models (`stg_*`).
- All `*_ts` columns are stored in UTC; apply operational offsets using store timezone metadata (`America/Los_Angeles`).
- Joins between dimensional models and core stores must use `store_key`; `dim_store` contains 21 rows whereas operational `stores` contains 20 rows.
- Fact shards partition by calendar month (`_YYYY_MM`); querying multi-month history requires explicit union across shards such as `fct_receipts_2026_05`, `fct_receipts_2026_06`, and `fct_receipts_2026_07`.