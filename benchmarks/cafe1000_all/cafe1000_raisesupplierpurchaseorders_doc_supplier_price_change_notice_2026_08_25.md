# Supplier Price Adjustments & Replenishment Schedule

Effective 2026-08-25 09:00:00, unit prices for contracted replenishment ingredients across green coffee importer, plant-milk distributor, paper-goods wholesaler, and cleaning-supplies vendor increase by a factor of 0.023202719132399442.

## Terminology

| Term | Definition |
| --- | --- |
| Replenishment Order | Internal stock replenishment request recorded in `store_replenishment_orders` (305 rows). |
| Contracted Supplier | Active vendor registered in `suppliers` (6 rows) mapped to 40 distinct `ingredients`. |
| Price Adjustment | Price increase rate of 0.023202719132399442 applied to `supplier_price_lists` (56 rows, $1,596.00). |
| Open Purchase Order | Active replenishment order in `purchase_orders` raised between 2026-08-01 and 2026-08-25. |

## Bespoke Metrics & Formulas

- **Adjusted Unit Cost** = `purchase_order_lines.unit_price` * (1 + 0.023202719132399442), evaluated against base rows in `supplier_price_lists`.
- **Order Total Discrepancy** = `purchase_orders.total_amount` - SUM(`purchase_order_lines.line_total`), flagged when discrepancy exceeds $0.00.
- **Supplier Invoice Discrepancy** = `supplier_invoices.total_amount` - SUM(`supplier_invoice_lines.total_price`), tracking 400 invoices ($109,155.20 total) against 1,200 line items ($2,430.00 total).

## Status Encodings

| Stored value | Meaning | Counts as active PO |
| --- | --- | --- |
| `OPEN` | PO generated and awaiting vendor fulfillment (40 rows, $13,200.20 total). | Yes |
| `RECEIVED` | Full receipt confirmed in `goods_receipts` (400 records). | No |
| `INVOICED` | Billed by vendor in `supplier_invoices` (400 records). | No |
| `CANCELLED` | PO voided prior to dispatch; excluded from replenishment runs. | No |

## Reporting Caveats

- Price changes apply strictly to purchase orders created on or after `2026-08-25 09:00:00`; lines created prior retain historical price list entries.
- The reporting warehouse table `fct_purchase_orders` contains 12 rows ($3,983.30) covering 2026-08-11 to 2026-08-18 and does not reflect open POs from 2026-08-19 to 2026-08-25.
- Header amounts in `purchase_orders` average $330.00 across 40 records, while `purchase_order_lines` average $4.92 across 110 records; do not join without line aggregation.
- Replenishment schedules must align with 305 rows in `store_replenishment_lines` and `shipments_to_stores` across the 2026-08-01 to 2026-08-25 operational window.