# Store s08 Daily Sales Flash Reference

Operational revenue flash reporting covers POS stores 1 through 8 across 20,896 receipts and $242,368.01 gross revenue (operational window 2026-08-01 to 2026-08-26). Store 8 (`pos_s08_tickets`) tracks 2,199 tickets totaling $24,804.11.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Flash Net Sales | Net revenue derived from daily POS register reconciliation for Z-report closure (`zrel_net_sales`). |
| POS Voids | Cancelled items or tickets logged prior to tender completion (`void_count`), tracked in `receipt_voids` (386 rows) and `pos_voids_raw` (348 rows). |
| Z-Report | Final register closing report record stored in `pos_z_reports` (426 total rows) and per-store tables like `pos_s08_z_reports` (50 rows). |
| Reconciliation | Register balancing record in `register_reconciliations` (468 rows) matched against `cash_drawer_counts` (468 rows). |

## 2. Bespoke Metric Formulas & Flash Figures

- **Flash Net Sales (Store s08)**: $1,007.36 for the reporting flash window; aggregate store ticket total reads $24,804.11 across 2,199 records (`pos_s08_tickets.total_amount`).
- **Void Count Formula**: `COUNT(void_id)` from `pos_voids_raw` or `receipt_voids`; flash snapshot reports 0 voids for store 8.
- **Tender Gross Revenue (Store s08)**: SUM(`pos_s08_tenders.amount`) equals $26,433.71 across 2,123 tender records.
- **Ticket Items Gross (Store s08)**: SUM(`pos_s08_ticket_items.item_total`) equals $25,538.90 across 5,647 line items (average ticket item $4.52).

## 3. Flash Reporting Summary by Store

| Store ID | Stored Net Sales (`zrel_net_sales`) | Void Count (`void_count`) | Included in Flash |
| --- | --- | --- | --- |
| 1 | $1,984.69 | 0 | Yes |
| 2 | $1,665.94 | 0 | Yes |
| 3 | $1,088.09 | 0 | Yes |
| 4 | $1,021.42 | 0 | Yes |
| 5 | $1,302.89 | 0 | Yes |
| 6 | $964.70 | 0 | Yes |
| 7 | $1,197.75 | 0 | Yes |
| 8 | $1,007.36 | 0 | Yes |

## 4. Reporting Caveats

- Flash figures reflect snapshot views (`view_daily_sales_flash_summary_*`) containing 8 corporate store rows per day; franchise stores (f01–f12) report separately in `franchise_daily_sales_reports`.
- Refunds (48 records corporate-wide totaling $352.00) post to `refunds` and do not debit `pos_s08_tickets` rows directly.
- Tender collections for Store 8 ($26,433.71 across 2,123 tenders) exceed ticket gross ($24,804.11 across 2,199 tickets) due to tips and tax allocations.