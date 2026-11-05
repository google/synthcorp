# Head Office Consolidated Operations Review - Week Ending 2026-08-07 18:00:00

## 1. Terminology

| Term | Definition |
| --- | --- |
| Qualifying Receipt | Completed register transaction in `receipts` excluding voids and returns; exactly 5,137 receipts for the week. |
| Franchise DSR | Record in `franchise_daily_sales_reports` submitted daily across 12 franchisees (72 total records). |
| Wholesale Invoiced | B2B orders closed in `wholesale_invoices` for 40 active wholesale accounts. |
| Reconciled Session | A register run where `register_reconciliations` matches `cash_drawer_counts` (126 closed sessions). |

## 2. Bespoke Metrics & Formulas

- **Consolidated Net Sales** = SUM(`receipts.subtotal`) minus SUM(`refunds.amount`) across stores; resolves to $47,685.81 for 5,137 receipts between `2026-08-01` and `2026-08-07`.
- **Tax Remittance Accrual** = SUM(`receipts.tax_amount`); calculates to $4,056.15 across all tax jurisdictions.
- **Franchise Gross Pipeline** = SUM(`franchise_daily_sales_reports.gross_sales`); totals $4,096.00 across 72 submitted reports (average ticket: $56.89).
- **Wholesale Order Volume** = SUM(`wholesale_orders.total_amount`); totals $19,800.00 across 66 orders (average invoice: $300.00).

## 3. Status and Category Encodings

| Stored value | Meaning | Counts toward net sales |
| --- | --- | --- |
| `completed` | Settled customer sale with matching tender in `receipt_payments` (5,111 records). | Yes |
| `voided` | Cancelled order tracked in `receipt_voids` (106 records). | No |
| `refunded` | Post-sale reversal in `refunds` (8 records, $24.00 total). | No |
| `settled` | Batch card processing in `cardproc_batches` (56 batches, $47,885.21). | Yes |

## 4. Reporting Caveats

- Franchise DSR submissions span `2026-08-01` to `2026-08-06`; records for `2026-08-07` remain unposted as of the 17:00:00 snapshot.
- Total raw rows in `receipts` are 5,320, but operational net sales strictly count the 5,137 qualifying completed receipts.
- Delivery aggregates combine DoorDash (383 orders, $3,298.75) and UberEats (373 orders, $3,101.00) with adjustments applied via `dd_adjustments` and `ue_disputes`.
- Inventory reconciliations apply to 8 corporate locations via `weekly_inventory_variance` on `2026-08-07`.