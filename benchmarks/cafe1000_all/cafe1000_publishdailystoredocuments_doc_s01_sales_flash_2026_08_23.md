# Store s01 Daily Sales Flash Reference

Operational snapshot for corporate store daily sales flash reporting covering stores 1 through 8.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Flash Sales | Preliminary daily gross/net sales compiled prior to register settlement reconciliation. |
| ZREL Net Sales | Revenue realized from completed sales transactions excluding voids, recorded via `zrel_net_sales`. |
| Void Count | Frequency of voided receipt lines or orders cancelled before final tender (`void_count`). |
| Z-Report | POS end-of-day register closure report stored in `pos_z_reports` and store-level tables (`pos_s01_z_reports`). |

## 2. Bespoke Metric Formulas & Targets

- **Flash Net Sales** = SUM(`zrel_net_sales`) across reporting stores; Store 1 evaluates to $1,728.65, Store 2 to $1,815.30, Store 3 to $1,389.01, Store 4 to $1,113.60, Store 5 to $1,379.38, Store 6 to $1,174.12, Store 7 to $1,111.72, and Store 8 to $997.65.
- **Store 1 Ticket Average** = SUM(`pos_s01_tickets.gross_amount`) ÷ COUNT(`pos_s01_tickets.ticket_id`), yielding $11.24 across 2,862 tickets.
- **Store 1 Tender Realization** = SUM(`pos_s01_tenders.amount`) ÷ COUNT(`pos_s01_tenders.tender_id`), producing $12.36 across 2,776 tenders.
- **Store Daily Void Rate** = `void_count` ÷ COUNT(`pos_tickets_raw.ticket_id`), currently 0 across all 8 flash reporting units.

## 3. Flash Reporting Store Values

| Store ID | Stored Net Sales | Stored Void Count | Counts toward Flash Revenue |
| --- | --- | --- | --- |
| `1` (s01) | $1,728.65 | 0 | Yes |
| `2` (s02) | $1,815.30 | 0 | Yes |
| `3` (s03) | $1,389.01 | 0 | Yes |
| `4` (s04) | $1,113.60 | 0 | Yes |
| `5` (s05) | $1,379.38 | 0 | Yes |
| `6` (s06) | $1,174.12 | 0 | Yes |
| `7` (s07) | $1,111.72 | 0 | Yes |
| `8` (s08) | $997.65 | 0 | Yes |

## 4. Reporting Caveats

- `pos_s01_z_reports` contains 66 closing sessions spanning 2026-08-01 through 2026-08-22; query against register reconciliation tables to audit unclosed batches.
- Daily sales flash views (`view_daily_sales_flash_summary_YYYY_MM_DD`) hold exactly 8 rows per daily partition (one row per corporate store).
- Do not mix raw ticket line volume (`pos_s01_ticket_items`: 7,305 rows) with ticket header count (`pos_s01_tickets`: 2,862 rows).
- Offline or staged ticket data in `stg_pos_tickets` reflects a partial ingest window (2026-08-07 to 2026-08-22) and must not override base flash summaries.