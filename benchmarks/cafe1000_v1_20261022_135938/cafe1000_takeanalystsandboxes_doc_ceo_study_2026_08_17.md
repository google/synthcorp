# CEO Store Network Performance Ranking Reference

Operational footprint: 26 stores, 12 franchisees, 2 brands, 3 regions, and 6 districts evaluated through 2026-08-17 14:00:00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Network Store | One of 26 physical properties tracked in `stores` and `properties`. |
| Register Session | POS terminal shift period; 306 sessions recorded across 18 active registers. |
| Company POS Ticket | Primary guest transaction row in `receipts`; 12,953 total count. |
| Franchise Sales Report | Out-of-register sales record in `franchise_daily_sales_reports`; 192 reports across 12 franchisees. |

## 2. Bespoke Metrics

- **Register Gross Productivity** = SUM(`receipts.gross_amount`) per store. Network gross is $137,621.58 across 12,953 tickets (average ticket $10.62).
- **Line Item Throughput** = COUNT(`receipt_lines.receipt_line_id`) / COUNT(DISTINCT `receipts.receipt_id`). Baseline is 31,502 lines over 12,953 receipts (2.43 items/ticket, average $4.50/line).
- **Online Channel Mix** = SUM(`online_orders.total_amount`) ÷ (SUM(`online_orders.total_amount`) + SUM(`receipts.gross_amount`)). Total online volume is $31,648.75 across 3,692 orders.
- **Franchise Royalty Base** = SUM(`franchise_daily_sales_reports.gross_sales`). Network baseline totals $11,176.00 (average $58.21 per report across 192 reports).

## 3. Status Encodings

| Stored value | Meaning | Counts toward ranking |
| --- | --- | --- |
| `receipts` | Completed in-store transaction (12,953 rows, $137,621.58) | Yes |
| `receipt_voids` | Line or ticket void prior to settlement (255 rows) | No |
| `refunds` | Post-tender reversal (32 rows, $168.00 gross amount) | No |
| `online_orders` | Remote dispatch/delivery ticket (3,692 rows, $31,648.75) | Yes |

## 4. Reporting Caveats

- Table `sbx_ceo_store_ranking` contains 0 rows; analyst rankings must be computed directly from `receipts` or staging extracts (`pos_s01_tickets` through `pos_s08_tickets`).
- Only 8 of the 26 network stores have dedicated register staging feeds (`pos_s01`–`pos_s08`), covering 12,171 of the 12,953 corporate receipts.
- Franchise reporting runs on a 1-day lag: `franchise_daily_sales_reports` ends on 2026-08-16, whereas company `receipts` extend through 2026-08-17.
- External delivery platform adjustments ($ -83.10 DoorDash, $ -87.55 UberEats) post via weekly settlement files and are excluded from register gross productivity.