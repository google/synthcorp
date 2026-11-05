# Marco Board Deck Sales Reconciliation — Reference Note

## 1. Terminology

| Term | Definition |
| --- | --- |
| Chain Sales | Consolidated sales across company stores (`pos_s01`–`pos_s08`) and franchise stores (`fr_f01`–`fr_f12`), excluding Bean Barn. |
| Bean Barn Exclusion | Filter explicitly omitting all 6 Bean Barn retail locations (`bb_tbl_store` / `bb_store_to_store_xref`) from board figures. |
| Z-Report Balance | Register closeout total from `pos_z_reports` reconciled against settlement tenders. |
| Daily Sales Flash | Daily store-level operational revenue view across 8 company-operated units (`view_daily_sales_flash_summary_*`). |

## 2. Metric Formulas & Thresholds

- **Net Chain Sales** = SUM(`receipt_payments.amount`) ($146,184.82, 12,488 rows) minus SUM(`refunds.amount`) ($168.00, 32 rows).
- **Tender Reconciled Revenue** = SUM(`pos_tenders.amount`) ($127,559.43, 10,967 rows); must match SUM(`pos_z_reports.total_amount`) ($127,559.43, 270 rows).
- **Franchise Reported Revenue** = SUM(`franchise_daily_sales_reports.gross_sales`) ($11,176.00, 192 rows across 12 franchisees, avg $58.21).
- **Discount Ratio** = SUM(`pos_discounts_raw.amount`) ($3,847.52, 6,599 rows) ÷ SUM(`pos_ticket_items_raw.amount`) ($123,660.20, 27,552 rows).

## 3. Store and Entity Encodings

| Stored value | Meaning | Counts toward deck |
| --- | --- | --- |
| `pos_s01`–`pos_s08` | Company-operated retail stores (8 stores, 18 registers) | Yes |
| `fr_f01`–`fr_f12` | Franchise partner locations (12 stores) | Yes |
| `bb_tbl_store` (`bb01`–`bb06`) | Acquired Bean Barn units (6 stores) | No |
| `stg_pos_tickets` | Staged POS ticket intake (6,273 tickets, $79,392.00) | Yes |
| `stg_bb_tickets` | Staged Bean Barn POS intake (313 tickets, $3,433.87) | No |

## 4. Reporting Caveats

- Bean Barn transactions (`bb_tbl_ticket`: 12,913 rows, $111,450.50) and terminal exports (`bb_bb01`–`bb_bb06`) must be strictly filtered out using `bb_store_to_store_xref`.
- Transaction voids in `pos_voids_raw` (223 rows) and `receipt_voids` (255 rows) carry zero settlement value; only `refunds` (32 rows, $168.00) debit gross sales.
- Target sandbox table `sbx_marco_board_deck_sales_final2` contains 0 rows in simulation state; queries must source upstream production tables.
- Reporting date windows differ: `franchise_daily_sales_reports` covers 2026-08-01 through 2026-08-16, while corporate store `receipts` run through 2026-08-17.