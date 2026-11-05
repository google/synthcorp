# Store s08 Daily Sales Flash Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Register-reconciled daily sales from `pos_z_reports` after line discounts. |
| Daily Flash | Snapshot across stores 1–8 (`view_daily_sales_flash_summary_2026_08_01` to `03`). |
| Void Count | Sum of voided transaction records logged in `pos_voids_raw` or `receipt_voids`. |
| Z-Report | Final end-of-shift register settlement recorded in `pos_s08_z_reports`. |

## 2. Metric Formulas & Thresholds

- **ZREL Net Sales**: SUM(`net_amount`) from `pos_z_reports`. Flash snapshot for Store 8 equals $815.02 (network stores range from $577.89 at Store 6 to $1,061.89 at Store 2).
- **Store 8 Gross Ticket Sales**: SUM(`total_amount`) from `pos_s08_tickets`. Evaluates to $1,553.07 across 163 tickets (average ticket $9.53).
- **Store 8 Tendered Revenue**: SUM(`amount`) from `pos_s08_tenders`. Evaluates to $1,617.01 across 157 payment lines (average $10.30).
- **Daily Void Total**: COUNT(`void_id`) from `pos_voids_raw`. Flash snapshot reports 0 voids for Store 8 and all 8 reporting stores.

## 3. Status Encodings

| Stored value | Meaning | Counts toward net sales |
| --- | --- | --- |
| `ZREL` | Reconciled register batch net sales in daily flash | Yes |
| `CLOSED` | Register session reconciled via `register_reconciliations` | Yes |
| `VOID` | Cancelled line or order in `receipt_voids` (46 total rows) | No |
| `SYNC_ERR` | Failed terminal export logged in `pos_sync_errors` (2 rows) | No |

## 4. Reporting Caveats

- `pos_s08_z_reports` contains 4 records spanning 2026-08-01 to 2026-08-02; flash reports isolate single-day snapshots ($815.02 for Store 8).
- Store 8 ticket item lines (`pos_s08_ticket_items`: 372 rows, $1,598.00) exceed ticket total ($1,553.07) due to line-level discounts before tax.
- Tender rows (157) are lower than ticket rows (163) in Store 8, indicating uncompleted tenders or batch voids.
- Company-wide `receipt_voids` holds 46 records, but daily sales flash views report 0 voids for active operational stores.