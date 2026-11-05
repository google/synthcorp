# Head Office Supplier Scorecard - Week Ending 2026-08-21 18:00:00

## 1. Terminology

| Term | Definition |
| --- | --- |
| Primary Supplier | One of 6 enterprise vendor entities tracked in `dim_supplier` and `qbo_vendor`. |
| Goods Receipt (GRN) | Store delivery acceptance log in `goods_receipts` (336 lots across 1,008 lines). |
| 3-Way Match | Validation pairing `purchase_orders`, `goods_receipts`, and `supplier_invoices`. |
| Certified Active | Supplier retaining valid quality audits in `supplier_certifications` (8 active records). |

## 2. Metric Formulas & Thresholds

- **Schedule Adherence (OTIF)**: 100 × (COUNT(`goods_receipts.id` WHERE `delivery_date` ≤ `purchase_orders.expected_delivery_date`) ÷ COUNT(`purchase_orders.id`)). Target: ≥ 98.0% across 34 POs ($10,643.05 gross).
- **Ingredient Quality Acceptance**: 100 × (SUM(`goods_receipt_lines.accepted_qty`) ÷ SUM(`goods_receipt_lines.received_qty`)). Evaluated across 1,008 receipt lines; floor threshold is 99.0%.
- **Price List Adherence**: SUM(`supplier_invoice_lines.line_amount` WHERE `unit_price` = `supplier_price_lists.unit_price`) ÷ SUM(`supplier_invoice_lines.line_amount`). Evaluated against 52 catalog entries ($1,378.00 base value).
- **Invoice Match Rate**: 100 × (COUNT(`supplier_invoices.id` WHERE `total_amount` = `purchase_orders.total_amount`) ÷ COUNT(`supplier_invoices.id`)). Target: 100.0% across 336 invoices ($91,668.72 total).

## 3. Status Encodings

| Stored Value | Meaning | Counts in Scorecard |
| --- | --- | --- |
| `MATCHED` | 3-way match confirmed between PO, receipt, and invoice lines. | Yes |
| `DELIVERED` | Receiving dock signed receipt in `goods_receipts`. | Yes |
| `UNPOSTED` | Invoice received ($91,668.72 total) but pending QBO bill creation. | No |
| `SETTLED` | Fully cleared payment voucher in `ap_payments` (27 items, $7,215.77). | Yes |

## 4. Reporting Caveats

- `purchase_orders` logging closed on 2026-08-18 (34 records), while `supplier_invoices` logged through 2026-08-21 (336 records); unlinked trailing invoices skip PO schedule scoring.
- `qbo_bill` contains 320 records ($87,411.92) versus 336 operational `supplier_invoices` ($91,668.72); 16 invoices ($4,256.80) remain unposted to GL.
- Disbursed settlement accounts for 27 `ap_payments` ($7,215.77) and 18 `qbo_bill_payment` records ($4,587.79); outstanding liabilities remain in `fin_mart_ap_aging` ($562,367.36).
- All 8 records in `supplier_certifications` carry an unexpired validity date of 2027-08-01; no active quality holds exist.