# Lockbox & Bulk EFT Cash Application Policy and Batch Audit Log (2026-08-14 14:00:00 to 2026-08-14 15:00:00)

## 1. Terminology

| Term | Definition |
| --- | --- |
| Coarse Remittance | One `customer_remittances` row representing an unitemized account-level lump-sum or partial payment without an `invoice_id` foreign key. |
| Itemized Payment | One `premium_payments` row (418 rows, $499,525.00 gross, 2026-08-01 11:00:17 to 2026-08-14 11:57:08) tied directly to an invoice. |
| Active Invoice | An `invoices` row (3,507 total rows, $3,753,495.00 gross, 2025-08-02 to 2026-08-14) eligible for cash allocation. |
| Batch Summary Views | `view_bulk_remittance_batch_summary_2026_08_07` (31 rows) and `view_bulk_remittance_batch_summary_2026_08_14` (19 rows). |

## 2. Cash Allocation & Metric Rules

- **Gross Remittance Pool** = SUM(`customer_remittances` amount) per `customer_id`. Across 50 total rows (2026-08-07 14:01:54 to 2026-08-14 14:58:05), gross is $49,318.17 ($986.36 average).
- **Mandatory FIFO Allocation Order** = Allocate customer remittance pool across active invoices (`i`) joined to `policies` (`p`, 3,396 rows) ordered strictly by:
  1. `i.effective_date ASC` (oldest invoice effective date first)
  2. `CASE WHEN p.line_of_business = 'AUTO' THEN 1 WHEN p.line_of_business = 'HOMEOWNERS' THEN 2 END ASC`
  3. `i.invoice_id ASC`
- **Invoice Allocation Formula** = `GREATEST(0, LEAST(invoice_balance_due, customer_remittance_pool - cumulative_prior_allocated_amount))` computed via window function over the Mandatory FIFO Allocation Order.

## 3. Encodings & Eligibility

| Column | Stored Value | Meaning | Eligible for Allocation |
| --- | --- | --- | --- |
| `customer_remittances.payment_method` | `LOCKBOX_CHECK` | `lockbox_check` channel lump-sum payment | Yes |
| `customer_remittances.payment_method` | `BULK_EFT` | `ach_bulk_debit` channel lump-sum payment | Yes |
| `invoices.status` | `OPEN` | Unpaid active invoice | Yes |
| `invoices.status` | `PARTIAL` | Partially paid active invoice | Yes |
| `invoices.status` | `PAST_DUE` | Delinquent active invoice | Yes |
| `policies.line_of_business` | `AUTO` | Personal Auto policy (Priority 1 on date ties) | Yes |
| `policies.line_of_business` | `HOMEOWNERS` | Homeowners policy (Priority 2 on date ties) | Yes |

## 4. Reporting Caveats

- Never join `customer_remittances` directly to `invoices` on `customer_id` without pre-aggregating or window-allocating; a direct join causes Cartesian duplication of collected cash balances across multiple invoices.
- `premium_payments` stops at 2026-08-14 11:57:08; payments in the 2026-08-14 14:00:00 to 15:00:00 window reside exclusively in `customer_remittances` (latest record 2026-08-14 14:58:05).