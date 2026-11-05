# Supplier Scorecard & AP Payment Run — Week Ending 2026-08-14

Reporting window `2026-08-08` to `2026-08-14` (as of `2026-08-14 16:00:00`): 6 active `suppliers`, 28 cumulative `goods_receipts` (126 `goods_receipt_lines`), 28 `supplier_invoices` ($15,306.29 total), and 14 `ap_invoices_paid` in the current weekly run.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Goods Receipt | One `goods_receipts` row (28 total) logging physical delivery; maps 1:1 to `supplier_invoices`. |
| Three-Way Match | Validation across `purchase_orders` (10 rows, $4,711.35), `goods_receipts` (28 rows), and `supplier_invoices` (28 rows). |
| Net-14 Run | Weekly Friday batch in `ap_payments` (28 cumulative rows; 14 paid in `2026-08-08`..`2026-08-14`). |
| Price Change Audit | Snapshot views `view_supplier_price_change_and_pos_2026_08_04` and `view_supplier_price_change_and_pos_2026_08_11` (4 rows each) tracking catalog shifts across 48 `supplier_price_lists` rows ($1,176.00). |
| Non-Inventory Vendor | Tracked in `service_vendors` (4 rows) for `maintenance_work_orders` (3 rows); excluded from `suppliers` scorecard. |

## 2. Metrics & Formulas

- **Invoice Match Rate** = `COUNT(ap_payments)` ÷ `COUNT(supplier_invoices)`. At week close: 28 ÷ 28 = 100.0% ($15,306.29 total; $546.65 average ticket).
- **Line Fill Accuracy** = `COUNT(goods_receipt_lines)` ÷ `COUNT(supplier_invoice_lines)`. Runs at 126 ÷ 126 = 1.00 across 40 `ingredients`.
- **Weekly AP Settlement Volume** = `COUNT(ap_payments)` where payment date falls in `2026-08-08`..`2026-08-14`. Equals 14 invoices paid (out of 28 cumulative `ap_payments` recorded on `2026-08-07` and `2026-08-14`).
- **PO Coverage Ratio** = `SUM(purchase_orders)` ($4,711.35 across 10 headers, 19 `purchase_order_lines`) ÷ `SUM(supplier_invoices)` ($15,306.29 across 28 headers) = 30.78%.

## 3. Procurement & AP Ledger Encodings

| Table / View | Stored Records | Financial Volume | Counts in Scorecard |
| --- | --- | --- | --- |
| `purchase_orders` | 10 (`2026-08-01`..`2026-08-11`) | $4,711.35 ($471.14 avg) | Yes (pre-authorized) |
| `goods_receipts` | 28 (126 lines) | Physical units only | Yes (on-time delivery) |
| `supplier_invoices` | 28 (`2026-08-01`..`2026-08-14`) | $15,306.29 ($546.65 avg) | Yes (AP liability) |
| `ap_payments` | 28 (`2026-08-07`..`2026-08-14`) | $15,306.29 ($546.65 avg) | Yes (14 in week 2) |
| `bank_transactions` | 16 (`2026-08-02`..`2026-08-15`) | $48,530.68 ($3,033.17 avg) | Cash clearing only |

## 4. Reporting Caveats

- Standing replenishment deliveries (18 of 28 `goods_receipts`) bypass `purchase_orders` and post directly to `goods_receipts` and `supplier_invoices`.
- `supplier_invoice_lines` (126 rows, $772.10 sum of unit costs, $6.13 average) and `purchase_order_lines` (19 rows, $106.81 sum, $5.62 average) store unit rates; always aggregate header totals from `supplier_invoices` ($15,306.29).
- Friday `ap_payments` runs (`2026-08-14`) settle in `bank_transactions` up to one calendar day later (`2026-08-15`), creating a 1-day timing gap against `journal_entries` (101 rows, ending `2026-08-14`).
- `weekly_inventory_variance` (80 rows, `total_variance_cost` = -$22,220.24 for the week) reflects post-receipt usage and `stock_counts`, not supplier short-shipping.