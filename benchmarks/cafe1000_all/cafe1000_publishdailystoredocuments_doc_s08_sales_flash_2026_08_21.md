# Store s08 Daily Sales Flash Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Net revenue recognized from POS daily register close Z-reports in `pos_z_reports` / `pos_s08_z_reports`. |
| Sales Flash | Rapid intraday snapshot recorded across 8 core stores in `view_daily_sales_flash_summary_*`. |
| Void Count | Count of voided transactions from `pos_voids_raw` or `receipt_voids` zeroing line items before completion. |
| Register Reconciliation | Balancing session verifying physical cash and terminal card settlements in `register_reconciliations`. |

## 2. Bespoke Metrics & Thresholds

- **Flash Net Sales** = `zrel_net_sales` per store; Store 8 logs $1,244.52 (combined 8-store flash total = $10,223.58).
- **Flash Void Rate** = `void_count` ÷ ticket volume; target is 0.00% (Store 8 and stores 1–7 all log `void_count = 0`).
- **Ticket Realization Rate** = SUM(`pos_s08_ticket_items.amount`) ÷ COUNT(`pos_s08_tickets.ticket_id`); Store 8 baseline is $4.50 item average across 4,487 items ($20,213.85 total).
- **Tender-to-Ticket Ratio** = SUM(`pos_s08_tenders.amount`) ÷ SUM(`pos_s08_tickets.amount`); Store 8 historical is $20,924.98 ÷ $19,621.89 = 1.066.

## 3. Status & Entity Encodings

| Stored Value | Meaning | Counts Toward Revenue |
| --- | --- | --- |
| `store_id = 8` | Store s08 flash: $1,244.52 ZREL net sales, 0 voids. | Yes |
| `store_id IN (1..7)` | Stores s01–s07 flash: $1728.79, $1841.07, $984.92, $1041.50, $1299.16, $1198.36, $885.26 (0 voids each). | Yes |
| `ZREL` | POS Z-report register final reading status code. | Yes |
| `VOID` | Cancelled order before drawer closure (`receipt_voids`, 316 rows total). | No |

## 4. Reporting Caveats

- Flash reporting indicates 0 voids across all 8 stores, but historical POS void logs (`pos_voids_raw`: 283 rows; `receipt_voids`: 316 rows) must be audited separately.
- Store s08 historical activity aggregates 1,823 tickets ($19,621.89 gross, $10.76 average) across 40 Z-reports between 2026-08-01 and 2026-08-20.
- POS tenders for s08 ($20,924.98 across 1,763 rows) exceed ticket gross ($19,621.89) due to tip additions and processing settlement buffers.
- Register recon rows (`register_reconciliations`: 378 rows) close on a shift basis; open drawer sessions are excluded from flash net sales.