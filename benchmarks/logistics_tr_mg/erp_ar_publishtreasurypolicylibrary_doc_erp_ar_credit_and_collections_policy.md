# Corporate Credit & Collections Policy

As of `2026-08-01 05:30:00`, the ledger holds 1 `tabCompany`, 50 `tabCustomer` accounts, 3 `tabBank_Account` records, 5 `tabItem` records, 450 `tabShipment` records (`2026-04-03` to `2026-07-31`), and 450 `tabSales_Invoice` records across 937 `tabSales_Invoice_Item` lines (`2026-04-03` to `2026-07-31`, gross revenue $5,278,270.00, average invoice $11,729.49, average line $5,633.16).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Open Invoice | A `tabSales_Invoice` row where `status IN ('Open', 'Partly Paid')` and `outstanding_amount > 0`. |
| Days Past Due (DPD) | `as_of_date - due_date` on `tabSales_Invoice` (in days). Never computed from `posting_date`. |
| Weekly Credit Review | Automated job running Sundays at 20:00 that populates `tabAR_Aging_Snapshot`, `tabCredit_Limit_Alert`, and `tabUnallocated_Cash_Summary`. |
| Credit Breach | Any customer whose `credit_utilization_pct` exceeds the 85.0% threshold during the weekly review. |

## 2. Aging Bucket Formulas & Thresholds

- **`bucket_0_30`** = `SUM(outstanding_amount)` from `tabSales_Invoice` for Open Invoices where `(as_of_date - due_date) <= 30` (includes invoices not yet past due where DPD <= 0).
- **`bucket_31_60`** = `SUM(outstanding_amount)` from `tabSales_Invoice` for Open Invoices where `(as_of_date - due_date)` is between 31 and 60 days inclusive.
- **`bucket_61_90`** = `SUM(outstanding_amount)` from `tabSales_Invoice` for Open Invoices where `(as_of_date - due_date)` is between 61 and 90 days inclusive.
- **`bucket_90_plus`** = `SUM(outstanding_amount)` from `tabSales_Invoice` for Open Invoices where `(as_of_date - due_date) > 90`.
- **Credit Alert Threshold** = `credit_utilization_pct > 85.0%` triggers a record in `tabCredit_Limit_Alert`.

## 3. Invoice Status Encodings

| Stored value | Meaning | Counts toward `tabAR_Aging_Snapshot` |
| --- | --- | --- |
| `Open` | Issued and unpaid (`outstanding_amount > 0`). | Yes |
| `Partly Paid` | Partially settled (`outstanding_amount > 0`). | Yes |
| Other statuses | Paid, cancelled, or draft (`outstanding_amount = 0`). | No |

## 4. Reporting Caveats

- Always calculate aging from `tabSales_Invoice.due_date`; using `posting_date` violates corporate credit policy.
- Invoices not yet due (`as_of_date <= due_date`) are grouped into `bucket_0_30`, not excluded.
- As of `2026-08-01 05:30:00`, `tabAR_Aging_Snapshot`, `tabCredit_Limit_Alert`, and `tabUnallocated_Cash_Summary` contain 0 rows prior to the Sunday 20:00 cycle.
- Payment and bank tables (`tabBank_Statement_Import`, `tabBank_Transaction`, `tabPayment_Entry`, `tabPayment_Entry_Reference`, `tabCash_Application_Exception`) currently hold 0 rows.