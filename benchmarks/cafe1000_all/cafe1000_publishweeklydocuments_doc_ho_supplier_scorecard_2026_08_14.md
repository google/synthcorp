# Head Office Supplier Scorecard - Week Ending 2026-08-14 18:00:00

Evaluates 6 active vendors (`suppliers`) across delivery schedule adherence, dairy/ingredient quality, and invoice accuracy for procurement operations through 2026-08-14.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Delivery Adherence | Receipt timestamp matching scheduled PO delivery window. |
| Line Match Rate | Alignment between `goods_receipt_lines` (672 rows) and `supplier_invoice_lines` (672 rows). |
| Invoice Accuracy | Complete monetary match between billed invoice amounts and approved price schedules. |
| Quality Compliance | Passing thresholds across `sanitation_checks` (224 rows) and `temperature_readings` (896 rows). |

## 2. Scorecard Metrics

- **Delivery Schedule Adherence** = COUNT(`fct_goods_receipts.receipt_id`) received on schedule ÷ COUNT(`fct_goods_receipts.receipt_id`) across 80 warehouse receipts; target is ≥ 95.0%.
- **Dairy Cold-Chain Compliance** = COUNT(`temperature_readings.reading_id`) within required range ÷ 896 total temperature readings; threshold is 100.0%.
- **Invoice Line Price Variance** = (`supplier_invoice_lines.unit_price` − `supplier_price_lists.rate`) ÷ `supplier_price_lists.rate`; target is 0.00% across 672 lines.
- **Goods-to-Invoice Match Ratio** = COUNT(`supplier_invoices.invoice_id`) matching `goods_receipts.receipt_id` (224 rows) ÷ 224 total invoices; target is 1.00.

## 3. Status Encodings

| Stored value | Meaning | Counts toward scorecard |
| --- | --- | --- |
| `RECEIVED` | Shipment verified and accepted in `goods_receipts` (224 rows). | Yes |
| `BILLED` | Vendor invoice processed in `supplier_invoices` (224 rows, $60,684.24). | Yes |
| `PAID` | Remittance completed in `ap_payments` (18 records, $4,587.79). | Yes |
| `OPEN` | Order placed in `purchase_orders` (28 rows, $9,147.65) awaiting intake. | No |

## 4. Reporting Caveats

- `fct_goods_receipts` warehouse mart covers 80 records (2026-08-08 to 2026-08-13), whereas operational `goods_receipts` contains 224 rows through 2026-08-14.
- `qbo_bill` contains 208 rows ($56,240.96) versus 224 `supplier_invoices` ($60,684.24), leaving 16 unposted invoices pending sync.
- All 8 `supplier_certifications` records list forward effective dates starting 2027-08-01 and cannot be used for current audit passes.
- `fct_purchase_orders` in the warehouse layer contains only 6 records ($2,487.90) dated 2026-08-11; raw PO reporting must query `purchase_orders` (28 rows).