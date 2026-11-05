# Staging Layer Data Catalog Specification

Catalog specification for 60 staging tables (`stg_*`) mapping 13 upstream source feeds with `source_row_id` lineage tracking and `loaded_at` UTC ingestion timestamps. Database state as of 2026-08-08 08:00:00.

## Terminology

| Term | Definition |
| --- | --- |
| 1:1 Staging | Direct snake_case table representation mirroring raw source schema without transformation. |
| `source_row_id` | Original primary key string or integer extracted verbatim from source payloads. |
| `loaded_at` | Timestamp marking physical insertion into warehouse staging. |

## Bespoke Metrics

- **Tender Gateway Variance** = SUM(`pos_tenders.amount`) − SUM(`cardproc_transactions.amount`); reads $49,801.67 against $49,714.41 (threshold: > $100.00 flags audit).
- **POS Sync Failure Rate** = COUNT(`pos_sync_errors.error_id`) ÷ COUNT(`pos_export_batches.batch_id`); currently 2 errors over 56 batches (threshold: > 0.05).
- **Delivery Adjustment Impact** = SUM(`dd_adjustments.amount`) + SUM(`ue_disputes.amount`); reads -$34.60 (24 rows) and -$37.40 (24 rows).

## Status and Category Encodings

| Stored value | Meaning | Counts |
| --- | --- | --- |
| `ZREL` | Zero-reward loyalty membership tier flagged in `view_member_zrel_count_2026_08_08`. | Yes |
| `America/Los_Angeles` | Primary timezone operating window across 20 `stores` and 20 `sched_locations`. | Yes |

## Reporting Caveats

- All 60 `stg_*` tables contain 0 rows at 2026-08-08 08:00:00; analytical queries must consume operational raw tables (`pos_tickets_raw`: 5,110 rows, `shop_orders`: 304 rows) until pipeline execution runs complete.
- Exactly 2 sync errors exist in `pos_sync_errors` across 56 batches generated between 2026-08-01 and 2026-08-07.
- Aggregator dispute adjustments (`dd_adjustments`, `ue_disputes`) contain negative values and must be cast to signed decimals during ingestion.
- Shift scheduling lineage pairs 417 `sched_shifts` to 417 `sched_time_clock` punches and 417 `sched_breaks` across 112 active employees.