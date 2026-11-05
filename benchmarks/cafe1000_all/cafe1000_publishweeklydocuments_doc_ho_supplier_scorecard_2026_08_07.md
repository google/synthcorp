# Head Office Supplier Scorecard - Week Ending 2026-08-07 18:00:00

Operational baseline across 6 suppliers (`suppliers`), 22 purchase orders ($6,659.75), 112 goods receipts, and 112 supplier invoices ($29,943.84) through simulation timestamp 2026-08-07 17:00:00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Fill Rate | Ratio of received units in `goods_receipt_lines` to ordered units in `purchase_order_lines`. |
| Delivery Window | Inbound delivery timestamp relative to PO expected date; evaluated across 112 `goods_receipts`. |
| Invoice Mismatch | Discrepancy between billed amounts in `supplier_invoice_lines` and received receipt values. |
| Critical Temperature | Cold-chain log recorded in `temperature_readings` (448 total rows) for dairy receipts. |

## 2. Metric Formulas and Thresholds

- **On-Time Delivery Rate** = COUNT(`goods_receipts` received on or before scheduled date) ÷ COUNT(`purchase_orders`); target is ≥ 95.0% across all 22 POs.
- **Dairy Quality Acceptance Rate** = 1.0 − (COUNT(`waste_log` records citing supplier defect) ÷ 336 `goods_receipt_lines`); target is 100%, flagged if dairy `temperature_readings` exceed 41°F.
- **Invoice Accuracy Rate** = COUNT(`supplier_invoices` matching PO line pricing exactly) ÷ 112 total `supplier_invoices`; threshold is ≥ 98.0% across $29,943.84 billed.
- **Payment Settlement Ratio** = SUM(`ap_payments.amount`) ÷ SUM(`supplier_invoices.total_amount`); current execution is $2,230.93 across 9 settled payments.

## 3. Status Encodings

| Stored value | Meaning | Evaluated in Scorecard |
| --- | --- | --- |
| `ACTIVE` | Supplier has active contract and valid `supplier_certifications` (8 rows). | Yes |
| `RECEIVED` | Inbound goods logged in `goods_receipts` (112 rows); initiates 3-way match. | Yes |
| `INVOICED` | Matched against `qbo_bill` (96 rows) and 112 `supplier_invoices`. | Yes |
| `PAID` | Cleared in `ap_payments` (9 records on 2026-08-07). | Yes |

## 4. Reporting Caveats

- All 22 `purchase_orders` were cut between 2026-08-01 and 2026-08-04; receipts logged after 2026-08-04 link to trailing open commitments.
- Ledger sync reflects 96 `qbo_bill` rows ($25,631.76) against 112 operational `supplier_invoices` ($29,943.84); 16 invoices remain in transit reconciliation.
- Quality holds table contains 0 rows; dairy rejections are currently isolated through 30 entries in `waste_log`.