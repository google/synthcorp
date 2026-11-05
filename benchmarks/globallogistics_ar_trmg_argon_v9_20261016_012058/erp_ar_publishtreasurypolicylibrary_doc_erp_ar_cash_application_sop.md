# Cash Application and Reconciliation SOP

As of 2026-08-01 05:30:00, across 1 company (`tabCompany`), 3 bank accounts (`tabBank_Account`), 50 customers (`tabCustomer`), and 5 items (`tabItem`), `tabSales_Invoice` holds 450 invoices (937 line items in `tabSales_Invoice_Item`; $5,278,270.00 gross revenue; $11,729.49 average invoice; $5,633.16 average line item) matching 450 shipments (`tabShipment`) from 2026-04-03 to 2026-07-31.

## 1. Terminology & Remittance Patterns

| Term | Definition |
| --- | --- |
| 1:1 Single-Invoice Settlement | One wire in `tabBank_Transaction` settles one open invoice in `tabSales_Invoice` via `tabPayment_Entry` and `tabPayment_Entry_Reference` (65% of wires). |
| 1:N Consolidated Remittance | One wire settles multiple open invoices via multiple `tabPayment_Entry_Reference` rows (15% of wires). |
| N:1 Partial Milestone Remittance | Multiple wires settle a single invoice across separate payment entries (12% of wires). |
| Unidentified Deposit | Incoming wire lacking sufficient remittance data for invoice matching (8% of wires). |

## 2. Matching Rules & Thresholds

- **Auto-match confidence threshold**: Configured via `auto_match_threshold = 0.95` in `tabCompany`. Candidate matches with `match_confidence >= 0.95` are automatically posted with `match_method = 'Auto'`.
- **Write-off tolerance**: Configured via `write_off_tolerance_eur = 2.5` in `tabCompany`. When an invoice payment shortfall is `<= 2.5` EUR, the difference is booked to `write_off_amount` on `tabPayment_Entry_Reference` and the invoice closes as `status = 'Paid'`.
- **Exception routing**: Unmatched deposits or matches with `match_confidence < 0.95` route to `tabCash_Application_Exception`.

## 3. Status & Method Encodings

| Table | Column | Stored Value | Meaning | Counts as Settled |
| --- | --- | --- | --- | --- |
| `tabPayment_Entry` | `match_method` | `'Auto'` | Automatically matched (`match_confidence >= 0.95`). | Yes |
| `tabSales_Invoice` | `status` | `'Paid'` | Settled in full or within the `2.5` EUR write-off tolerance. | Yes |
| `tabCash_Application_Exception` | `status` | `'Open'` | Unmatched or low-confidence deposit in exception queue. | No |
| `tabCash_Application_Exception` | `status` | `'Suspense'` | Stale unresolved exception escalated from `'Open'`. | No |

## 4. Reporting Caveats

- As of 2026-08-01 05:30:00, `tabBank_Statement_Import`, `tabBank_Transaction`, `tabPayment_Entry`, `tabPayment_Entry_Reference`, `tabCash_Application_Exception`, `tabAR_Aging_Snapshot`, `tabCredit_Limit_Alert`, and `tabUnallocated_Cash_Summary` contain 0 rows.
- Small residual balances `<= 2.5` EUR on `'Paid'` invoices are recorded in `tabPayment_Entry_Reference.write_off_amount`, not as open AR.