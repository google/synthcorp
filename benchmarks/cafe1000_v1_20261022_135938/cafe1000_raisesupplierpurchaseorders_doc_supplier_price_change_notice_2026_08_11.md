# Supplier Price Adjustment & Replenishment Reference

Effective `2026-08-11 09:00:00`, contracted replenishment ingredient prices adjust by a factor of 0.03013027481781252 across 6 vendors in `suppliers`.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Contracted Ingredient | Catalog item in `ingredients` (40 total rows) mapped to active supplier agreements. |
| Replenishment PO | Order in `purchase_orders` (28 orders totaling $9,147.65 gross) issued to suppliers. |
| Price List Entry | Stored unit rate in `supplier_price_lists` (48 rows, $1,176.00 gross, average $24.50). |
| Change Request | Modification event in `price_change_requests` (1 active row) setting price multipliers. |

## 2. Metrics

- **Adjusted Unit Cost** = `unit_price` * (1 + 0.03013027481781252), read from `supplier_price_lists.unit_price`, effective `2026-08-11 09:00:00`.
- **Purchase Order Extended Cost** = `quantity` * `unit_price`, read from `purchase_order_lines` (79 rows, $330.40 gross, average $4.18).
- **Invoice Line Price Variance** = `supplier_invoice_lines.unit_price` - `purchase_order_lines.unit_price`; variance > $0.00 blocks automatic payment.

## 3. Supplier Encodings

| Stored value | Meaning | Subject to 0.03013 Price Adjustment |
| --- | --- | --- |
| `green coffee importer` | Unroasted coffee bean supplier | Yes |
| `plant-milk distributor` | Dairy-alternative beverage supplier | Yes |
| `paper-goods wholesaler` | Cups, lids, and paper consumables distributor | Yes |
| `cleaning-supplies vendor` | Store sanitation and chemical supplier | Yes |

## 4. Reporting Caveats

- POs dated before `2026-08-11 09:00:00` in `purchase_orders` (window 2026-08-01 to 2026-08-11) evaluate against historical rates in `supplier_price_lists`.
- Reconcile `supplier_invoices` (176 rows, $47,663.52) against `supplier_invoice_lines` (528 rows, $1,069.20 gross); adjustments apply strictly to lines created after the effective timestamp.
- Warehouse inbound receipts in `dc_receipts` (31 rows) and store goods receipts in `goods_receipts` (176 rows) must not be repriced retroactively.
- Existing inventory in `green_coffee_lots` (4 rows, logged 2026-07-25 to 2026-07-28) retains standard historic cost.