# Store s08 Daily Sales Flash: Operational Reference

Operational sales flash covering 8 reporting stores, including Store 8 (`pos_s08_tickets`), from 2026-08-01 through 2026-08-07.

## 1. Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Net revenue derived from finalized register Z-reports (`pos_z_reports` / daily flash views). |
| Flash Void Count | Number of line or ticket voids logged in daily flash reconciliation (`receipt_voids` / `pos_voids_raw`). |
| Register Reconciliation | Daily settlement matching drawer cash to recorded POS tenders (`register_reconciliations`, 126 sessions). |
| Store s08 | Store ID 8, recording 517 tickets, 1,109 ticket items, and 12 Z-reports. |

## 2. Bespoke Metric Formulas & Thresholds

- **ZREL Net Sales** = `SUM(zrel_net_sales)` from `view_daily_sales_flash_summary_YYYY_MM_DD` across reporting units.
- **Store s08 Flash Net Sales** = $1,085.01 reported in daily flash summary; total store gross ticket revenue is $4,602.94 across 517 rows in `pos_s08_tickets`.
- **System-Wide Flash Net Sales** = $7,247.46 total across stores 1 through 8 (s01: $1,197.95, s02: $1,242.65, s03: $721.79, s04: $817.99, s05: $729.47, s06: $753.02, s07: $699.58, s08: $1,085.01).
- **Void Flash Threshold** = Flag any store session where `void_count` > 0. Current flash reports indicate 0 voids for all 8 stores.

## 3. Status Encodings & Store Coverage

| Store ID | Table Source | ZREL Net Sales | Flash Void Count | Included in Flash |
| --- | --- | --- | --- | --- |
| `1` | `pos_s01_tickets` | $1,197.95 | 0 | Yes |
| `2` | `pos_s02_tickets` | $1,242.65 | 0 | Yes |
| `3` | `pos_s03_tickets` | $721.79 | 0 | Yes |
| `4` | `pos_s04_tickets` | $817.99 | 0 | Yes |
| `5` | `pos_s05_tickets` | $729.47 | 0 | Yes |
| `6` | `pos_s06_tickets` | $753.02 | 0 | Yes |
| `7` | `pos_s07_tickets` | $699.58 | 0 | Yes |
| `8` | `pos_s08_tickets` | $1,085.01 | 0 | Yes |

## 4. Reporting Caveats

- Total table-level `pos_voids_raw` contains 85 records and `receipt_voids` contains 106 records across the full simulation window, but the daily flash slice reports 0 voids for all 8 stores.
- Store s08 ticket tenders (`pos_s08_tenders`) sum to $4,863.35 across 497 records, exceeding ticket subtotal ($4,602.94) due to tip allocations and tax.
- POS Z-reports (`pos_s08_z_reports`, 12 records) cover 2026-08-01 through 2026-08-06; intraday flash on 2026-08-07 relies on active register sessions prior to EOD closing.
- Sync discrepancies must account for 2 logged records in `pos_sync_errors`.