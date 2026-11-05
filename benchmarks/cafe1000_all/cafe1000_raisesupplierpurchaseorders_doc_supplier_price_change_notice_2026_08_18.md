# Supplier Price Adjustments & Replenishment Order Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| Replenishment Order | An inventory restock request logged in `purchase_orders` or `store_replenishment_orders`. |
| Contracted Ingredient | Raw material in `ingredients` sourced via contracted supplier tiers across 52 `supplier_price_lists` rows. |
| Price Adjustment Factor | Contractual multiplier of 0.05652240231874327 applied to base catalog pricing as of 2026-08-18 09:00:00. |
| Vendor Line | Individual item commitment in `purchase_order_lines` (95 total records, $426.80 gross value). |

## 2. Bespoke Metric Formulas

- **Adjusted Unit Cost** = `supplier_price_lists.unit_price` × (1 + 0.05652240231874327) effective 2026-08-18 09:00:00 for active contracted vendor categories.
- **PO Line Total** = `purchase_order_lines.quantity` × `purchase_order_lines.unit_price`, averaging $4.49 per line across 95 order lines.
- **Supplier Order Value** = SUM(`purchase_orders.total_amount`), evaluating 34 purchase orders totaling $10,643.05 (mean ticket: $313.03).
- **Goods Receipt Completion Rate** = COUNT(`goods_receipts.receipt_id`) ÷ COUNT(`purchase_orders.po_id`) across the 2026-08-01 to 2026-08-18 operating window.

## 3. Status and Category Encodings

| Stored Value | Meaning | Counts in Open Replenishment |
| --- | --- | --- |
| `green coffee importer` | Importer vendor tier supplying raw coffee lots. | Yes |
| `plant-milk distributor` | Distributor tier for dairy-alternative beverages. | Yes |
| `paper-goods wholesaler` | Packaging and consumable paper product vendor. | Yes |
| `cleaning-supplies vendor` | Store sanitation and chemicals partner. | Yes |

## 4. Reporting Caveats

- Price changes apply strictly to purchase orders issued on or after `2026-08-18 09:00:00`; historical POs (34 rows dated 2026-08-01 through 2026-08-18) retain original lines.
- Billed inventory costs in `supplier_invoices` (288 rows, $78,339.04) and `qbo_bill` (272 rows, $74,144.32) reflect pre-adjustment unit amounts prior to the adjustment cutoff.
- Warehouse replenishment in `store_replenishment_orders` (218 lines) draws from existing stock and does not reflect supplier unit price increases until distribution center receipt.