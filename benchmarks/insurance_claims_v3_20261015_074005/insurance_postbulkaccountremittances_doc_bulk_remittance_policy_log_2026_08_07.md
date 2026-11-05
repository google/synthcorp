# Lockbox & Bulk EFT Cash Application Policy and Batch Audit Log (2026-08-07 14:00:00 to 15:00:00)

## 1. Terminology

| Term | Definition |
| --- | --- |
| Lump-sum remittance | Account-level payment in `customer_remittances` (31 rows, $30,555.19 gross, $985.65 avg) without an `invoice_id` foreign key. |
| Itemized payment | Invoice-level payment in `premium_payments` (208 rows, $250,487.50 gross, $1,204.27 avg, window 2026-08-01 11:00:17 to 2026-08-07 11:59:47). |
| Active invoice | Any row in `invoices` (3,261 total rows, $3,560,102.85 gross, $1,091.72 avg, window 2025-08-02 to 2026-08-07) eligible for cash allocation. |
| Batch summary view | `view_bulk_remittance_batch_summary_2026_08_07` (31 rows), mirroring the 2026-08-07 14:01:54 to 14:58:47 batch window. |

## 2. Cash Allocation & Metric Rules

- **Strict FIFO Allocation Order**: Allocate unitemized `customer_remittances` across a customer's active `invoices` ordered by `i.effective_date ASC`, then `CASE WHEN p.line_of_business = 'AUTO' THEN 1 WHEN p.line_of_business = 'HOMEOWNERS' THEN 2 END ASC`, then `i.invoice_id ASC` (joining `policies p` on `3,199` rows).
- **Cumulative Invoice Demand**: Calculate running invoice balance per `customer_id` using a window function over the Strict FIFO Allocation Order before deducting account-level remittance cash.
- **Unallocated / Residual Balance**: `GREATEST(0, invoice_balance - allocated_remittance_cash)` after sequentially exhausting the customer's lump-sum remittance pool.

## 3. Encodings & Precedence

| Column | Stored Value | Meaning / Channel | Eligible for Allocation / Precedence |
| --- | --- | --- | --- |
| `customer_remittances.payment_method` | `LOCKBOX_CHECK` | `lockbox_check` channel | Yes (account-level pool) |
| `customer_remittances.payment_method` | `BULK_EFT` | `ach_bulk_debit` channel | Yes (account-level pool) |
| `invoices.status` | `OPEN`, `PARTIAL`, `PAST_DUE` | Unpaid or partially paid active invoices | Yes (receives FIFO cash) |
| `policies.line_of_business` | `AUTO` | Personal Auto policy | Priority 1 on same `effective_date` |
| `policies.line_of_business` | `HOMEOWNERS` | Homeowners policy | Priority 2 on same `effective_date` |

## 4. Reporting Caveats

- **Cartesian Duplication Hazard**: Never join `customer_remittances` directly to `invoices` on `customer_id` without pre-aggregating or window-allocating; doing so multiplies collected cash across every invoice held by the customer (`customers`: 3,000 rows).
- **Disjoint Payment Windows**: `premium_payments` ends at `2026-08-07 11:59:47`, whereas `customer_remittances` spans `2026-08-07 14:01:54` to `2026-08-07 14:58:47`.
- **Zero-Row Tables**: `commission_statements` contains 0 rows at simulation timestamp `2026-08-07 14:00:00` and must not be inner-joined in cash reconciliation queries.