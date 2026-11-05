# Store s04 Daily Sales Flash Reference

Operational revenue flash and register reconciliations for Store s04 (`store_id = 4`) and estate stores across 2026-08-01 through 2026-08-14.

## Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Revenue realized from closed register sessions, matching POS Z-report totals after discounts and item-level exclusions. |
| Register Void | Pre-tender cancellation recorded in `receipt_voids` or `pos_voids_raw`; does not post to net revenue. |
| Sales Flash | Daily performance snapshot extracted from `view_daily_sales_flash_summary_YYYY_MM_DD` (8 store rows per daily view). |
| Z-Report Reconciliation | Daily register closure alignment between `register_reconciliations` (252 rows) and POS export batches. |

## Bespoke Metric Formulas & Thresholds

- **Store s04 Flash Net Sales**: SUM(`zrel_net_sales`) = $854.52 for `store_id = 4` across the flash summary slice; total void count is 0.
- **Estate Flash Sales Aggregate**: SUM(`zrel_net_sales`) across all 8 reporting stores (`store_id` 1–8) equals $8,629.31, with 0 voids.
- **Store s04 Raw POS Ticket Volume**: 1,114 tickets in `pos_s04_tickets` totaling $11,626.75 gross revenue (average ticket $10.44).
- **Store s04 Item & Tender Settlement**: 2,684 ticket items ($11,967.25) settled across 1,059 tender transactions ($12,277.93).

## Store Flash Summary (2026-08-01 Snapshot)

| Store ID | Stored Net Sales (`zrel_net_sales`) | Void Count (`void_count`) | Flash Status |
| --- | --- | --- | --- |
| 1 | $1,336.04 | 0 | Verified |
| 2 | $1,472.42 | 0 | Verified |
| 3 | $861.34 | 0 | Verified |
| 4 (Store s04) | $854.52 | 0 | Verified |
| 5 | $1,115.07 | 0 | Verified |
| 6 | $905.41 | 0 | Verified |
| 7 | $1,065.33 | 0 | Verified |
| 8 | $1,021.18 | 0 | Verified |

## Reporting Caveats

- `pos_s04_z_reports` contains 26 rows covering 2026-08-01 to 2026-08-13; intraday flash views exclude open unclosed sessions.
- Network voids in `receipt_voids` total 210 system-wide, but register void counts evaluate to 0 in daily flash snapshots.
- Store s04 raw tender amount ($12,277.93) exceeds raw ticket net ($11,626.75) due to tips, modifier add-ons, and tax collections.
- `int_voids_and_comps` lists 40 rows across 2026-08-08 to 2026-08-12 with $0.00 gross amount; do not rely on it for non-zero comp deductions.