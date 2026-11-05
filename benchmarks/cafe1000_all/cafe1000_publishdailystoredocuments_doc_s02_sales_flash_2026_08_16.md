# Store s02 Daily Sales Flash & Revenue Reconciliation

## Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Final net sales posted from register Z-reports via `pos_s02_z_reports` after tax and discount adjustments. |
| Daily Sales Flash | Fast-closing sales summary generated across corporate stores 1–8 (`view_daily_sales_flash_summary_*`). |
| Void Count | Sum of canceled line items or tickets recorded in `pos_voids_raw` and `receipt_voids`. |
| Register Reconciliation | End-of-shift alignment matching cash drawer actuals against session totals in `register_reconciliations`. |

## Metric Formulas & Thresholds

- **ZREL Net Sales (s02)**: SUM(`zrel_net_sales`) = $1,256.91 across flash reporting, compared to store total $19,525.36 across 1,886 tickets in `pos_s02_tickets`.
- **Flash Void Count**: SUM(`void_count`) = 0 for store_id 2 during the active flash window; network-wide voids stand at 240 rows in `receipt_voids` and 213 rows in `pos_voids_raw`.
- **Average Ticket Amount**: `total_amount` ÷ ticket count; s02 baseline is $10.35 across 1,886 tickets.
- **Tender Capture Ratio**: SUM(`amount` from `pos_s02_tenders`) ÷ SUM(`total_amount` from `pos_s02_tickets`); s02 registers captured $20,656.17 across 1,812 tender records.

## Status Encodings

| Stored value | Meaning | Counts toward revenue |
| --- | --- | --- |
| `ZREL` | Register daily Z-report reconciliation released. | Yes |
| `COMPLETED` | Fully settled receipt in `receipts` / `pos_s02_tickets`. | Yes |
| `VOID` | Voided before payment in `receipt_voids` (240 rows total). | No |
| `REFUND` | Settled line reversed post-close in `refunds` (32 rows total). | No |

## Reporting Caveats

- Flash reports record store_id 2 at $1,256.91 net sales with 0 voids, while store 1 logged $1,342.35 and store 3 logged $913.71.
- `pos_s02_z_reports` contains 45 Z-report batches spanning 2026-08-01 through 2026-08-15; records after 2026-08-15 03:14:54 remain unbatched.
- Total tender gross for s02 ($20,656.17) exceeds ticket gross ($19,525.36) due to tips and over-tendering captured in `pos_s02_tenders`.
- Shift reconcile rows in `register_reconciliations` (288 rows across all units) must be joined on `register_session_id`, not cashier ID.