# Store s02 Daily Sales Flash & Reconciliation Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| Daily Sales Flash | Accelerated daily revenue snapshot from `view_daily_sales_flash_summary_2026_08_08`. |
| ZREL Net Sales | Net realized sales revenue from completed POS tickets excluding taxes and voided lines. |
| Void Count | Sum of transaction cancellation events logged via `pos_voids_raw` or `receipt_voids`. |
| Z-Report | End-of-day register closure and reconciliation summary row in `pos_s02_z_reports`. |

## 2. Bespoke Metric Formulas and Thresholds

- **ZREL Net Sales** = `SUM(pos_s02_tickets.net_amount)` where status indicates finalized release; Store 2 totals `$1,383.44` on the 2026-08-08 sales flash.
- **Store Flash Void Count** = `COUNT(void_id)` from `pos_voids_raw`; threshold is `0` per store flash run (all 8 stores reported `0` voids).
- **Register Net Over/Short** = `SUM(pos_s02_tenders.amount) - SUM(pos_s02_tickets.total_amount)`; Store 2 cumulative tenders total `$9,827.97` across 962 records vs `$9,293.41` ticket volume across 1,006 records.

## 3. Status Encodings

| Stored value | Meaning | Counts toward net sales |
| --- | --- | --- |
| `ZREL` | Released standard item revenue | Yes |
| `VOID` | Cancelled order line in `receipt_voids` (136 system rows) | No |
| `REFUND` | Customer refund in `refunds` (16 rows, $72.00 gross) | No |

## 4. Reporting Caveats

- Store 2 (`store_id = 2`) operational window spans 2026-08-01 to 2026-08-08 under the `America/Los_Angeles` timezone with 24 total Z-reports.
- Flash snapshots capture 8 active stores (Store 1: $1,503.43; Store 2: $1,383.44; Store 3: $895.77; Store 4: $1,001.98; Store 5: $864.76; Store 6: $993.43; Store 7: $805.05; Store 8: $884.14), each reflecting 0 voids.
- Tickets tied to unsynchronized POS terminals (`pos_sync_errors` count: 3) are excluded from the daily flash until reconciliations clear.
- Full ticket item totals in `pos_s02_ticket_items` account for 2,209 rows and `$9,596.35` gross value before flash discounting.