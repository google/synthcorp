# Supplier Scorecard & AP Payment Run — Week Ending 2026-08-07

Week `2026-08-01` to `2026-08-07` (as of `2026-08-07 16:00:00`): 6 `suppliers`, 6 `purchase_orders` ($2,995.71), 14 `goods_receipts`, 14 `supplier_invoices` ($7,552.78), and 14 `ap_payments` ($7,552.78).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Active Supplier | One of 6 rows in `suppliers` (with 6 matching `supplier_contacts`); excludes the 4 `service_vendors`. |
| Catalog Item | One of 44 rows in `supplier_price_lists` ($990.00 total, $22.50 average) covering 40 `ingredients`. |
| Three-Way Match | 1:1:1 alignment across `goods_receipts` (14), `supplier_invoices` (14), and `ap_payments` (14), plus exact line parity between `goods_receipt_lines` (63) and `supplier_invoice_lines` (63). |
| Net-14 Batch Run | Friday settlement executing all `ap_payments` on `2026-08-07` for invoices received `2026-08-01` through `2026-08-07`. |

## 2. Metrics & Formulas

- **Receipt-to-Invoice Line Match** = `COUNT(supplier_invoice_lines)` ÷ `COUNT(goods_receipt_lines)`. Current week is 63 ÷ 63 = 1.00 (average `supplier_invoice_lines` unit amount is $6.13, totaling $386.05).
- **AP Settlement Ratio** = `SUM(ap_payments)` ÷ `SUM(supplier_invoices)`. Current week is $7,552.78 ÷ $7,552.78 = 1.00 across 14 `ap_invoices_paid` ($539.48 average ticket).
- **PO-to-Invoice Conversion** = `SUM(purchase_orders)` ($2,995.71 across 6 orders, $499.29 average; 15 `purchase_order_lines` at $6.01 average) vs. `SUM(supplier_invoices)` ($7,552.78).
- **Price Variance Monitor** = Tracked via `view_supplier_price_change_and_pos_2026_08_04` (4 rows); flags catalog changes mid-week.

## 3. Ledger & View Encodings

| Stored Artifact / Table | Volume & Window | Counts Toward Weekly AP Score |
| --- | --- | --- |
| `purchase_orders` | 6 rows (`2026-08-01` to `2026-08-04`), $2,995.71 | Yes (ordering window) |
| `goods_receipts` | 14 rows (63 `goods_receipt_lines`) | Yes (delivery performance) |
| `supplier_invoices` | 14 rows (`2026-08-01` to `2026-08-07`), $7,552.78 | Yes (AP liability) |
| `ap_payments` | 14 rows (`2026-08-07`), $7,552.78 | Yes (disbursement) |
| `bank_transactions` | 8 rows (`2026-08-02` to `2026-08-08`), $24,339.35 | No (aggregates AP with 7 `card_settlements` of $448.10) |
| `green_coffee_lots` | 4 rows (`2026-07-25`) | No (prior-period lot intake; 2 `roast_batches` ran `2026-08-02` to `2026-08-05`) |

## 4. Reporting Caveats

- `purchase_orders` ($2,995.71 across `2026-08-01`..`2026-08-04`) represent under 40% of `supplier_invoices` ($7,552.78 across `2026-08-01`..`2026-08-07`); standing deliveries generate `goods_receipts` without a new PO.
- All 14 `ap_payments` execute on `2026-08-07`, but `bank_transactions` (8 rows across 1 `bank_accounts`, averaging $3,042.42) settle through `2026-08-08`—filter bank queries to `<= '2026-08-07'` to avoid post-cutoff clearing rows.
- Physical inventory (`stock_counts`, 40 rows on `2026-08-07`) and `weekly_inventory_variance` (40 rows, `total_variance_cost` = -$13,526.66) post after `goods_receipts` close and do not reduce `ap_payments`.