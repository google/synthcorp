# Marco Board Deck Sales Reconciliation — Reference Note

Validates Marco chain performance across Days 1–24 from `sbx_marco_board_deck_sales_final2` with Bean Barn explicitly excluded.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Company Store | Corporate units S01–S08 (8 stores) reporting via `pos_s01_tickets` through `pos_s08_tickets` and unified `receipts`. |
| Franchise Store | Licensed units F01–F12 (12 stores, 12 agreements) reporting via `franchise_daily_sales_reports`. |
| Bean Barn (BB) | Acquired brand operating 6 stores (`bb_tbl_store`); excluded from Marco board sales reconciliation. |
| Wholesale Sales | B2B revenue billed via `wholesale_invoices` (197 invoices) across 40 wholesale accounts. |

## 2. Bespoke Metrics

- **Company POS Gross Sales** = SUM(`receipts.total_amount`) across 16,112 receipts ($178,032.88, average ticket $11.05).
- **Franchise Gross Sales** = SUM(`franchise_daily_sales_reports.gross_sales`) across 240 records ($13,976.00, average $58.23).
- **Wholesale Invoiced Sales** = SUM(`wholesale_invoices.total_amount`) across 197 records ($59,100.00, average $300.00).
- **Digital Web Revenue** = SUM(`web_orders.total_amount`) across 788 orders ($38,493.00, average $48.85).

## 3. Brand & Status Encodings

| Stored value | Meaning | Included in Deck |
| --- | --- | --- |
| Marco Brand | Core chain: 8 corporate stores (`pos_s01`–`pos_s08`) + 12 franchise stores (`dim_brand` ID 1). | Yes |
| Bean Barn Brand | Excluded banner: 6 stores BB01–BB06, 13,521 tickets (`bb_tbl_ticket`), $118,649.50. | No |
| `receipt_voids` | Cancelled tickets: 316 records, $3,776.00 in refund requests. | No |
| `refunds` | Settled customer returns: 40 records, totaling $264.00. | Deducted |

## 4. Reporting Caveats

- Filter out the 6 Bean Barn locations (`bb_tbl_store`) from all retail aggregates; Marco deck sales only cover the 20 Marco stores.
- `receipt_payments` records 15,551 transactions totaling $189,211.50; variance against receipt revenue reflects split tenders and tips ($26,583.54 in `tip_pools`).
- Third-party delivery disputes (`dd_adjustments` at -$103.25; `ue_disputes` at -$108.75) apply to channel settlement batches, not store register gross.
- Franchise daily sales reflect 20 reporting days per store (2026-08-01 through 2026-08-20; 240 rows total).