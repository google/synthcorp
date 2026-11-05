# GlobalLogistics AG — AR & Treasury Charter

Snapshot `2026-08-01 05:30:00`: 1 company (`tabCompany`), 50 customers (`tabCustomer`), 5 items (`tabItem`), 450 shipments (`tabShipment`) and 450 invoices (`tabSales_Invoice`, 937 rows in `tabSales_Invoice_Item`) spanning `2026-04-03` to `2026-07-31`. Gross invoice revenue is `5,278,270.00` EUR (average `11,729.49` EUR per invoice; `5,633.16` EUR per line item).

## 1. Terminology

| Term | Definition |
| --- | --- |
| House Bank Mandate | Exclusive EUR collection across 3 accounts in `tabBank_Account`; all `tabSales_Invoice` and `tabBank_Transaction` rows are denominated in EUR. |
| Daily Statement Ingestion | Automated 07:00 AM batch loading bank files into `tabBank_Statement_Import` and `tabBank_Transaction`. |
| Segregation of Duties (SoD) | Strict operational boundary separating billing (`tabSales_Invoice`), cash application (`tabPayment_Entry`, `tabPayment_Entry_Reference`), and treasury exception resolution (`tabCash_Application_Exception`). |
| Standard Payment Terms | Net-30 terms enforced across customer master records (`payment_terms_days = 30` in `tabCustomer`). |

## 2. Metrics & Thresholds

- **Credit Utilization Percentage** = `(total_outstanding / credit_limit) * 100` evaluated per customer.
- **Credit Escalation Rule** = Triggers an alert row in `tabCredit_Limit_Alert` whenever a customer's Credit Utilization Percentage `>= 85.0%`, governed by `credit_alert_threshold_pct = 85.0` in `tabCompany`.
- **Invoice Due Date** = Invoice posting date + `payment_terms_days` (`30` days from `tabCustomer`).

## 3. House Bank & Ingestion Encodings

| Stored Institution (`tabBank_Account`) | Statement Format | Currency | Active Mandate |
| --- | --- | --- | --- |
| Deutsche Bank Frankfurt | `CAMT.053` | `EUR` | Yes |
| BNP Paribas Paris | `CAMT.053` | `EUR` | Yes |
| Citibank New York | `SWIFT MT940` | `EUR` | Yes |

## 4. Reporting Caveats

- As of `2026-08-01 05:30:00` (prior to the 07:00 AM ingestion cutoff), downstream treasury and AR sub-ledger tables contain `0` rows: `tabBank_Statement_Import`, `tabBank_Transaction`, `tabPayment_Entry`, `tabPayment_Entry_Reference`, `tabCash_Application_Exception`, `tabAR_Aging_Snapshot`, `tabCredit_Limit_Alert`, and `tabUnallocated_Cash_Summary`.
- Because `tabCredit_Limit_Alert` currently holds `0` rows, live credit exposure audits must calculate `total_outstanding / credit_limit * 100 >= 85.0` directly from customer and invoice tables rather than querying alert logs.
- All `5,278,270.00` in `tabSales_Invoice` (`450` rows) and `tabSales_Invoice_Item` (`937` rows) is recorded in `EUR` without FX conversion, including receipts routed through Citibank New York.