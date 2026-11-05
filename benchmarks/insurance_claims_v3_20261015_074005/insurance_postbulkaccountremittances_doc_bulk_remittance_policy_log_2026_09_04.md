# Lockbox & Bulk EFT Cash Application Policy and Batch Audit Log (2026-09-04 14:00:00 to 2026-09-04 15:00:00)

## 1. Terminology

| Term | Definition |
| --- | --- |
| Bulk Remittance | Coarse account-level lump-sum payment in `customer_remittances` (106 rows, $116,386.21 gross, $1,097.98 average ticket) without an `invoice_id` foreign key. |
| Itemized Payment | Invoice-level payment recorded directly in `premium_payments` (1,036 rows, $1,134,600.00 gross, $1,095.17 average ticket). |
| Active Invoice | Billed obligation in `invoices` (4,275 total rows across 3,000 `customers` and 4,001 `policies`, $4,377,152.00 gross, $1,023.90 average) eligible for cash allocation. |
| Batch Audit View | Weekly summary snapshot; `view_bulk_remittance_batch_summary_2026_09_04` logs 19 rows for the 2026-09-04 batch window (prior weeks: 31, 19, 19, and 18 rows). |

## 2. Cash Allocation & Ordering Rules

- **Customer Remittance Pool** = `SUM(customer_remittances.amount)` per `customer_id` where `payment_method IN ('LOCKBOX_CHECK', 'BULK_EFT')`.
- **Strict FIFO Allocation Order** = Allocate customer remittance pool across active invoices (`i.status IN ('OPEN', 'PARTIAL', 'PAST_DUE')`) ordered by:
  1. `i.effective_date ASC` (oldest invoice effective date first)
  2. `CASE WHEN p.line_of_business = 'AUTO' THEN 1 WHEN p.line_of_business = 'HOMEOWNERS' THEN 2 END ASC` (Personal Auto takes strict precedence over Homeowners within the same `effective_date`)
  3. `i.invoice_id ASC`
- **Cumulative Invoice Allocation** = Apply rolling sum of invoice balances per `customer_id` in FIFO order against the Customer Remittance Pool before joining or aggregating across invoice rows.

## 3. Encodings & Precedence

| Column | Stored Value | Meaning / Channel | Counts / Precedence |
| --- | --- | --- | --- |
| `customer_remittances.payment_method` | `LOCKBOX_CHECK` | `lockbox_check` channel | Yes (Account-level lump sum) |
| `customer_remittances.payment_method` | `BULK_EFT` | `ach_bulk_debit` channel | Yes (Account-level lump sum) |
| `invoices.status` | `OPEN`, `PARTIAL`, `PAST_DUE` | Active unpaid or partially paid invoices | Yes (Eligible for FIFO allocation) |
| `policies.line_of_business` | `AUTO` | Personal Auto policy | Priority 1 (within same `i.effective_date`) |
| `policies.line_of_business` | `HOMEOWNERS` | Homeowners policy | Priority 2 (within same `i.effective_date`) |

## 4. Reporting Caveats

- Never join `customer_remittances` directly to `invoices` on `customer_id` without pre-aggregating or window-allocating; doing so causes Cartesian duplication of collected cash balances across multiple invoices.
- `customer_remittances` spans `2026-08-07 14:01:54` to `2026-09-04 14:58:40`, whereas `premium_payments` spans `2026-08-01 11:00:17` to `2026-09-04 11:57:06` and `invoices` spans `2025-08-02` to `2026-09-04`.
- Unitemized partial payments in `customer_remittances` must exhaust higher-priority invoices completely before any residual cash applies to the next invoice in the FIFO sequence.