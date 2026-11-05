# Day 26 Warehouse Archival and Partition Runbook

Operational state as of 2026-08-26 10:00:00 across active tables, migration backups, and historical partitions.

## Terminology

| Term | Definition |
| --- | --- |
| Sealed Partition | Immutable monthly table partition detached from live writes (e.g., `receipts_archive_2026_05`). |
| Shard Cutover Backup | Static migration backup table created prior to schema consolidation (`bb_tbl_ticket_migrated_bak_20260822`). |
| Backfill Queue | Pending and historical model re-execution tasks tracked in `wh_backfill_queue`. |
| Live Ingestion Partition | Active operational fact store (`receipts`, `receipt_lines`) handling current traffic. |

## Bespoke Metric Formulas and Thresholds

- **Backfill Failure Rate** = COUNT(`wh_backfill_errors.id`) ÷ COUNT(`wh_backfill_queue.id`). Warning threshold is > 0.04 (current: 6 errors ÷ 126 tasks = 0.0476).
- **Average Live Ticket Value** = SUM(`receipts.total_amount`) ÷ COUNT(`receipts.id`). Baseline runs at $11.60 ($242,368.01 across 20,896 receipts).
- **Line Modifier Attach Ratio** = COUNT(`receipt_line_modifiers.modifier_option_id`) ÷ COUNT(`receipt_lines.id`). Reads 31,392 modifiers over 53,838 lines (0.583 ratio).

## Storage Partition and Archive Encodings

| Stored partition / table | Meaning | Included in live reporting |
| --- | --- | --- |
| `receipts_archive_2026_05` | May 2026 closed partition (6,123 rows). | No |
| `receipts_archive_2026_06` | June 2026 closed partition (6,123 rows). | No |
| `receipts_archive_2026_07` | July 2026 sealed archival set (18,607 rows). | No |
| `receipts_v1` | Pre-migration v1 snapshot through 2026-08-19 (14,533 rows). | No |
| `receipts` | Active production transactions 2026-08-01 to 2026-08-26 (20,896 rows). | Yes |

## Reporting Caveats

- Live reporting queries must source `receipts` (20,896 rows) and `receipt_lines` (53,838 rows); do not union `receipts_v1` (14,533 rows) or `receipts_bak_20260815` to avoid duplicate ticket counting.
- `wh_backfill_queue` holds 126 records (window 2026-07-18 to 2026-08-21); unresolved issues reside exclusively in `wh_backfill_errors` (6 rows from 2026-08-16 to 2026-08-21).
- Shard migration tables `bb_tbl_ticket_migrated_bak_20260822` (13,551 rows) and `bb_tbl_ticket_line_migrated_bak_20260822` (21,818 rows) are cold retention snapshots and must not be purged during Day 26 maintenance.
- Partition reconciliations for August 26 rely on single-row audit checks: `gc_reload_count_2026_08_26`, `void_count_2026_08_26`, and `member_zrel_count_2026_08_26`.