# Systems Unification & POS Integration Reference Note

## Terminology

| Term | Definition |
| --- | --- |
| BB Cross-Reference | Mapping between legacy BB locations (`bb_tbl_store`, 6 rows) and core stores via `bb_store_to_store_xref` (6 rows). |
| Staged Ticket | Raw POS ticket loaded into staging (`stg_pos_tickets`, 4,858 rows) prior to receipt unification. |
| Unified Receipt | Standardized transaction entity in `int_receipts_unified` (5,307 rows, $61,991.80 gross revenue). |
| Customer De-duplication | Key resolution mapping 2,400 `bb_tbl_customer` and 1,200 `shop_customers` into 800 `dim_customer` rows. |

## Bespoke Metrics & Formulas

- **POS Ticket Staging Rate** = `COUNT(stg_pos_tickets.ticket_id)` ÷ `COUNT(pos_tickets_raw.ticket_id)`. Yields 4,858 ÷ 9,968 (48.74%).
- **Receipt Unification Capture** = `COUNT(int_receipts_unified.receipt_id)` ÷ `COUNT(receipts.receipt_id)`. Yields 5,307 ÷ 11,385 (46.61%).
- **Receipt Line Ingestion Ratio** = `SUM(int_receipt_lines_unified.line_amount)` ÷ `SUM(receipt_lines.line_amount)`. Evaluates to $63,847.75 (13,861 lines) ÷ $123,086.55 (27,454 lines).
- **Customer Consolidation Ratio** = `COUNT(int_customers_unified.customer_id)` ÷ (`COUNT(bb_tbl_customer.customer_id)` + `COUNT(shop_customers.customer_id)`). Yields 800 ÷ 3,600 (22.22%).

## Status Code & Dataset Encodings

| Stored value | Meaning | Valid entity count |
| --- | --- | --- |
| `int_receipts_unified` | Consolidated transaction tier across POS and online channels (2026-08-08 to 2026-08-14). | 5,307 |
| `stg_pos_tickets` | Stage layer for POS tickets (2026-08-07 22:30:42 to 2026-08-14 03:12:35). | 4,858 |
| `pos_sync_errors` | POS terminal export batch sync failures flagged for reconciliation. | 7 |
| `bb_store_to_store_xref` | Active mapping cross-references between legacy brand BB and unified store identifiers. | 6 |

## Reporting Caveats

- `stg_bb_tickets` and `stg_bb_ticket_lines` currently contain 0 rows; historical legacy BB ticket extraction has not yet completed staging.
- POS staging (`stg_pos_tickets`, 4,858 rows) is restricted to 2026-08-07 through 2026-08-14, excluding raw POS records between 2026-08-01 and 2026-08-07.
- Store dimensions reflect an unmerged location: `int_stores_unified` contains 20 rows, whereas `dim_store` contains 21 rows and base `stores` contains 26 rows.
- Customer deduplication resolves down to exactly 800 records across `int_customers_unified`, `dim_customer`, and `loyalty_members`.