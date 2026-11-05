# Systems Inventory: BarnTill POS, Payroll Export, and Inventory Ledger

## Terminology

| Term | Definition |
| --- | --- |
| `pos_export_batches` | Batch control manifest for POS staging ingestion (112 batches recorded, 2026-08-01 to 2026-08-14). |
| BarnTill (`bb_*`) | Legacy POS subsystem mapped across 6 store entities (`bb_store_to_store_xref`) and 6 terminal configs (`bb_tbl_terminal`). |
| PayNorth Export | Timekeeping source feed reading from `time_punches` (905 records) and `stg_sched_time_clock` (435 staged punches). |
| Inventory Ledger | Perpetual inventory movement logs in `stock_movements` (2,878 rows) aggregated to `int_inventory_positions` (2,162 rows). |

## Metric Formulas and Thresholds

- **Tender Balancing Variance** = SUM(`pos_tenders.amount`) − SUM(`pos_z_reports.amount`). Reconciles register sessions; total equals $0.00 across $110,122.26 recorded volume.
- **Raw POS Discount Mix** = SUM(`pos_discounts_raw.amount`) ÷ SUM(`pos_ticket_items_raw.amount`). Reads landing tables; current ratio is 3.13% ($3,343.45 across $106,874.70 line gross).
- **Perpetual Ledger Valuation** = SUM(`int_inventory_positions.total_cost`). Valued across 2,162 active records at $922,128.21.
- **Labor Punch Count** = COUNT(`fct_time_punches.punch_id`). Exactly matches staging volume in `stg_sched_time_clock` at 435 units (scheduled shift templates range from 05:30 to 13:00).

## Status Encodings

| Stored value | Meaning | System / Table | Counts in reporting |
| --- | --- | --- | --- |
| `pos_sync_errors` | Ingestion failure log entries (7 total rows). | `pos_sync_errors` | No |
| `pos_voids_raw` | Line item void cancellations (198 raw records). | `pos_voids_raw` | No |
| `dim_status_code` | Master pipeline entity status dimension (8 rows). | `dim_status_code` | Yes |
| `pos_software_versions`| Deployed POS client binary releases (2 version rows). | `pos_software_versions` | Yes |

## Reporting Caveats

- `pay_periods` defines 2 future cycles (2026-08-17 to 2026-08-31); actual `fct_payroll_lines` contains 0 rows because payroll has not yet run.
- BarnTill direct file tables (`bb_bb01_*` through `bb_bb06_*`) are empty (0 rows); core POS landing ingestion flows strictly through `pos_tickets_raw` (9,968 rows).
- Direct staging tables `stg_pos_tenders`, `stg_pos_discounts`, and `stg_pos_voids` contain 0 rows; downstream queries must reference `pos_tenders` (9,597 rows) or `fct_tenders` (5,125 rows).
- Archive partitions `receipts_archive_2026_05`, `2026_06`, and `2026_07` contain 6,123 rows each and must not be joined directly with active `receipts` (11,385 rows).