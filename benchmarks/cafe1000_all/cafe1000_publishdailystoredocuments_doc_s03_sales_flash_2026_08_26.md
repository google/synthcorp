# Store s03 Daily Sales Flash Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Net recognized sales from closed register sessions reported via Z-reports (`pos_z_reports`). |
| Void Count | Total count of voided receipts/items recorded before transaction closure (`void_count` / `receipt_voids`). |
| Flash Summary | Daily snapshot view across active stores (e.g., `view_daily_sales_flash_summary_2026_08_26`). |
| POS S03 | Company-operated store location identifier `store_id = 3` (POS feed `pos_s03_tickets`). |

## 2. Metrics & Formulas

- **Store Flash Net Sales** = SUM(`zrel_net_sales`) derived from daily flash views. Store 3 posts 1088.09 across flash runs.
- **Store Flash Void Count** = SUM(`void_count`). Store 3 reports 0 in flash reconciliations.
- **Store s03 Cumulative POS Ticket Revenue** = SUM(`total_amount`) in `pos_s03_tickets` ($23,538.49 across 2,039 tickets, average $11.54).
- **Store s03 POS Tender Gross** = SUM(`amount`) in `pos_s03_tenders` ($24,958.11 across 1,965 tenders, average $12.70).
- **Store s03 Item Sales** = SUM(`line_total`) in `pos_s03_ticket_items` ($24,229.35 across 5,343 lines, average $4.53).

## 3. Flash Reporting Comparison (Stores 1–8)

| Stored Value (`store_id`) | Meaning / Store | `zrel_net_sales` | `void_count` | Included in Flash |
| --- | --- | --- | --- | --- |
| `1` | Store s01 | $1,984.69 | 0 | Yes |
| `2` | Store s02 | $1,665.94 | 0 | Yes |
| `3` | Store s03 | $1,088.09 | 0 | Yes |
| `4` | Store s04 | $1,021.42 | 0 | Yes |
| `5` | Store s05 | $1,302.89 | 0 | Yes |
| `6` | Store s06 | $964.70 | 0 | Yes |
| `7` | Store s07 | $1,197.75 | 0 | Yes |
| `8` | Store s08 | $1,007.36 | 0 | Yes |

## 4. Reporting Caveats

- `pos_s03_z_reports` contains 50 closed session reports between 2026-08-01 and 2026-08-25; flash views isolate current single-day batches.
- Flash table values show `void_count = 0` across all 8 reporting stores, whereas physical voids exist in central `receipt_voids` (386 rows).
- POS tender totals ($24,958.11) exceed ticket sales ($23,538.49) due to tips, drawer balances, or partial splits.
- Do not join franchise summaries (`fr_f01`–`fr_f12`) for store 3; franchise records track external territories.