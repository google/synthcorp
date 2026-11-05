# Warehouse Model Guide: Historical Snapshots (`snap_`)

## Terminology

| Term | Definition |
| --- | --- |
| `dbt_scd_id` | Unique surrogate hash fingerprint identifying an entity state version. |
| `dbt_valid_from` | Timestamp when a dimension attribute state became effective. |
| `dbt_valid_to` | Timestamp when a dimension state was superseded; `NULL` for current records. |
| Point-in-time join | Range join matching transactional timestamps between `dbt_valid_from` and `dbt_valid_to`. |

## Metric Formulas

- **Current Version Flag** = `dbt_valid_to IS NULL`, applied to filter active dimension states.
- **Historical Price Match** = transaction timestamp >= `dbt_valid_from` AND (transaction timestamp < `dbt_valid_to` OR `dbt_valid_to IS NULL`), resolving catalog prices from `snap_price_list_history`.
- **Agreement Version Duration (Days)** = DATEDIFF('day', `dbt_valid_from`, COALESCE(`dbt_valid_to`, CAST('2026-08-08 13:00:00' AS TIMESTAMP))), measuring duration from `snap_franchise_agreement_history`.

## Snapshot Status Encodings

| Stored Value | Meaning | Counts as Active |
| --- | --- | --- |
| `NULL` | Open interval in `dbt_valid_to`; record is current version. | Yes |
| Timestamp | Superseded record interval closed by subsequent snapshot execution. | No |
| `ZREL` | Released customer status code tracked in member snapshot profiles. | Yes |

## Reporting Caveats

- Target snapshot models (`snap_dim_store_history`, `snap_dim_product_history`, `snap_dim_customer_history`, `snap_price_list_history`, `snap_lease_history`, `snap_franchise_agreement_history`) contain 0 rows at simulation timestamp 2026-08-08 13:00:00.
- Base operational dimension counts available for snapshotting: 20 `stores`, 40 `products`, 800 `dim_customer` rows, 3 `price_lists`, 26 `leases`, and 12 `franchise_agreements`.
- Model execution state reflects 10 definitions in `wh_snapshots_registry` but 0 rows in `wh_model_runs`.
- Operational agreement windows start on 2026-01-15 for `franchise_agreements` and span 2025-01-01 to 2026-01-01 for `leases`; transactions prior to these dates lack historical contracts.