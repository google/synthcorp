# Supplier Replenishment & Price Adjustment Reference

Effective 2026-08-04 09:00:00 across contracted suppliers (including green coffee importer, plant-milk distributor, paper-goods wholesaler, and cleaning-supplies vendor).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Contracted Replenishment Ingredient | Raw input tracked in `ingredients` (40 active rows) mapped to `supplier_price_lists`. |
| Price Adjustment Factor | Standard scalar of `0.0732198687048061` applied to baseline price list entries. |
| Open Purchase Order | Active row in `purchase_orders` committing replenishment stock to stores or distribution centers. |
| Goods Receipt | Intake confirmation in `goods_receipts` validating received purchase order line items. |

## 2. Bespoke Metrics & Formulas

- **Adjusted Unit Price**: `unit_price` = `base_price` * (1 + 0.0732198687048061) rounded to standard currency precision in `supplier_price_lists`.
- **Purchase Order Line Net**: `line_total` = `quantity` * `unit_price` in `purchase_order_lines` (64 records, $209.45 total across 22 `purchase_orders`).
- **Invoice Line Variance**: `variance_amount` = `supplier_invoice_lines.unit_price` - `purchase_order_lines.unit_price`; flags discrepancy if > 0.
- **Replenishment Target Par**: Evaluated against `par_levels` (320 rows across 32 `storage_locations`).

## 3. Status Code Encodings

| Stored value | Meaning | Counts toward open PO balance |
| --- | --- | --- |
| `OPEN` | Order raised, pending full goods intake. | Yes |
| `PARTIAL` | Order partially received across `goods_receipt_lines`. | Yes |
| `RECEIVED` | Fulfillment fully received; matches 64 `goods_receipts`. | No |
| `BILLED` | Invoiced by supplier; matches 64 `supplier_invoices`. | No |

## 4. Reporting Caveats

- Unit price adjustment `0.0732198687048061` applies strictly to records timestamped on or after `2026-08-04 09:00:00`.
- The 22 `purchase_orders` ($6,659.75 total, avg $302.72) and 64 `supplier_invoices` ($17,108.88 total) span the operational window 2026-08-01 through 2026-08-04.
- Historical `supplier_price_lists` (44 rows, $990.00 total) reflect pre-adjustment prices for transactions prior to effective timestamp.
- Warehouse replenishment aligns with `dc_inventory` (40 rows) and `store_replenishment_orders` (51 rows); cross-check before recalculating open liability.