# Supplier Ordering and Inventory Management Guide

As of `2026-08-01 04:00:00`: 6 `suppliers`, 6 `supplier_contacts`, 4 `storage_locations`, 40 `ingredients`, 40 `par_levels`, 40 `supplier_price_lists`, 2 `purchase_orders` (`2026-08-01`), 9 `purchase_order_lines`, and 4 `green_coffee_lots` (`2026-07-25`).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Par Gap | `par_levels.par_quantity` minus on-hand stock at the mapped `storage_locations` row; order triggered when on-hand ≤ `par_levels.reorder_point`. |
| Morning Drop | Daily `05:30` dairy and pastry delivery aligned with earliest `shift_templates` (`05:30`–`06:00`). |
| Three-Way Match | Reconciliation of `purchase_order_lines`, `goods_receipt_lines`, and `supplier_invoice_lines` required before posting `ap_payments`. |
| Lot Trace | Linkage of `green_coffee_lots` (4 rows) to `roast_batch_inputs`, `roast_batches`, and `cupping_sessions`. |

## 2. Metrics and Formulas

- **Reorder Quantity** = `par_levels.par_quantity` − current stock when stock ≤ `par_levels.reorder_point` across the 40 `par_levels` rows.
- **PO Header Total** = SUM(`purchase_orders` gross amount) = `$1,111.80` across 2 orders (average `$555.90` per order).
- **Catalog Unit Price Average** = SUM(`supplier_price_lists` amount) ÷ 40 = `$820.00` ÷ 40 = `$20.50`.
- **PO Line Unit Average** = SUM(`purchase_order_lines` unit metric) ÷ 9 = `$55.15` ÷ 9 = `$6.13`.

## 3. Pipeline Table States

| Table | Stored Row Count | Operational Window / Total | Counts as Settled Inventory |
| --- | --- | --- | --- |
| `supplier_price_lists` | 40 | `$820.00` total (`$20.50` avg) | No (reference pricing) |
| `purchase_orders` | 2 | `2026-08-01` (`$1,111.80` total) | No (open commitment) |
| `purchase_order_lines` | 9 | `$55.15` aggregate (`$6.13` avg) | No (awaiting receipt) |
| `green_coffee_lots` | 4 | Received `2026-07-25` | Yes (raw bean stock) |
| `goods_receipts` / `stock_movements` | 0 | None logged by `04:00:00` | Yes (once posted) |

## 4. Reporting Caveats

- At `2026-08-01 04:00:00`, the `05:30` delivery has not arrived: `goods_receipts`, `goods_receipt_lines`, `stock_movements`, `supplier_invoices`, `supplier_invoice_lines`, and `ap_payments` all have 0 rows.
- `purchase_order_lines` metric sum (`$55.15`) tracks unit price across the 9 lines, whereas `purchase_orders` (`$1,111.80`) stores extended order totals.
- Roasting and QA have not commenced for the `2026-07-25` `green_coffee_lots`: `roast_batches`, `roast_batch_inputs`, and `cupping_sessions` have 0 rows.
- Weekly physical inventory has not run: `stock_counts`, `waste_log`, and `weekly_inventory_variance` contain 0 rows.