# Head Office Supplier Scorecard - Week Ending 2026-08-28 18:00:00

Evaluation period 2026-08-01 through 2026-08-28 across 6 suppliers (`dim_supplier`), 40 purchase orders, 448 goods receipts, and 448 supplier invoices.

## Terminology

| Term | Definition |
| --- | --- |
| PO | Row in `purchase_orders` linked to procurement lines in `purchase_order_lines`. |
| Goods Receipt | Physical store intake event in `goods_receipts` (448 rows) matching `goods_receipt_lines` (1,344 rows). |
| Invoice Match | 3-way reconciliation among `purchase_order_lines`, `goods_receipt_lines`, and `supplier_invoice_lines`. |
| Scorecard Week | 7-day reporting cycle closing Fridays at 18:00:00 (active evaluation snapshot: 2026-08-28 17:00:00). |

## Metric Formulas and Thresholds

- **Delivery Schedule Adherence (OTIF)** = Count of `goods_receipts` where delivery timestamp <= scheduled arrival divided by total `fct_purchase_orders` (18 rows in warehouse mart). Target threshold is >= 95.0%.
- **Ingredient & Dairy Quality Rate** = 1.0 - (`waste_log` line count [92 rows] / total `goods_receipt_lines` [1,344 rows]). Target threshold is >= 98.5%.
- **Invoice Price Accuracy** = Count of `supplier_invoice_lines` (1,344 rows, total $2,721.60) matching `supplier_price_lists` (56 rows, $1,596.00 total) divided by total billed lines. Target threshold is 100%.
- **AP Settlement Compliance** = Settled `ap_payments` (36 rows, $9,509.36) against `supplier_invoices` (448 rows, $122,287.92). Target threshold is 0 unapproved variances.

## Status Encodings

| Stored value | Meaning | Counts in Scorecard |
| --- | --- | --- |
| `ACTIVE_L2` | Fully onboarded tier-2 ingredient supplier | Yes |
| `ZREL` | Quality release approved at goods intake | Yes |
| `HOLD_QA` | Inventory quarantined under QA review | No |
| `INV_MISMATCH` | Line price differs from contract rate | No |

## Reporting Caveats

- PO creation spans 2026-08-01 to 2026-08-25 (`purchase_orders`), whereas intake receipts continue through 2026-08-28.
- Warehouse analytical tables reflect a subset of verified transactions: `fct_purchase_orders` contains 18 records ($6,540.45) out of 40 transactional POs ($13,200.20).
- Supplier invoices in QuickBooks (`qbo_bill`, 432 rows, $117,951.76) lag core operational intake (`supplier_invoices`, 448 rows, $122,287.92) by 16 unposted bills.
- Waste events (`waste_log`, 92 rows) include local store operational dial-in losses; filter by supplier ingredient lot ID to avoid penalizing dairy vendors.