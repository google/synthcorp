# POS Mirror and Footfall Shard Table Specification

Technical specification for the 32 per-store POS mirror tables (`pos_s01` through `pos_s08` across tickets, ticket items, tenders, and z-reports) and 32 weekly footfall export shard tables (`hourly_traffic_s01_wk1` through `hourly_traffic_s08_wk4`). All 64 tables instantiate in an empty state (0 rows) as of 2026-08-01 10:00:00 ready for downstream ETL ingest.

## Terminology

| Term | Definition |
| --- | --- |
| `ticket_ts_local` | Transaction timestamp column recorded strictly in store local time (`America/Los_Angeles`), NOT UTC. |
| POS Mirror | Isolated per-store tables (`pos_s01` to `pos_s08`) holding store-level `tickets`, `ticket_items`, `tenders`, and `z_reports`. |
| Footfall Shard | Weekly store sensor traffic export tables named `hourly_traffic_s<store>_wk<week>` for stores `s01`–`s08` and weeks `wk1`–`wk4`. |
| Z-Report Mirror | End-of-day register reconciliation table (`pos_s<store>_z_reports`) holding terminal balancing totals. |

## Metric Formulas and Thresholds

- **Shard Traffic Total** = SUM(`traffic_count`) evaluated over individual shards `hourly_traffic_s01_wk1` through `hourly_traffic_s08_wk4`.
- **Mirror Item Gross** = SUM(`item_price` * `quantity`) reading from `pos_s[01-08]_ticket_items`.
- **Tender Balancing Variance** = ABS(SUM(`tender_amount`) - `total_amount`), evaluating `pos_s[01-08]_tenders` against `pos_s[01-08]_tickets`; variance threshold is > $0.00.

## Reporting Caveats

- All 32 POS mirror tables and 32 footfall export shard tables contain exactly 0 rows at baseline timestamp 2026-08-01 10:00:00.
- `ticket_ts_local` stores local store wall-clock time (`America/Los_Angeles`); cross-table joins to UTC audit feeds require explicit conversion.
- Shards partition stores `s01` through `s08` across weeks `wk1` through `wk4`; the remaining stores of the 20 total `stores` estate do not route into these shards.
- Downstream ETL must ingest `tickets` and `tenders` mirrors before triggering balancing checks against `pos_s[01-08]_z_reports`.