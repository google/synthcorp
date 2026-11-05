# Lockbox & Bulk EFT Cash Application Policy and Batch Audit Log (2026-08-28 14:00:00 to 2026-08-28 15:00:00)

## 1. Terminology

| Term | Definition |
| --- | --- |
| Lump-Sum Remittance | A coarse account-level payment in `customer_remittances` (87 rows, $93,240.94 gross, $1,071.73 average ticket, window `2026-08-07 14:01:54` to `2026-08-28 14:57:09`) lacking an `invoice_id` foreign key. |
| Itemized Payment | An invoice-bound payment in `premium_payments` (843 rows, $968,412.50 gross, $1,148.77 average ticket, window `2026-08-01 11:00:17` to `2026-08-28 11:54:56`). |
| Active Invoice | A billing record in `invoices` (4,023 rows, $4,167,442.11 gross, $1,035.90 average ticket, `2025-08-02` to `2026-08-28`) eligible for cash allocation. |
| Batch Summary View | Weekly bulk remittance audit views: `2026_08_07` (31 rows), `2026_08_14` (19 rows), `2026_08_21` (19 rows), and `2026_08_28` (18 rows). |

## 2. Cash Allocation & Metrics

- **FIFO Cash Application Order**: Unitemized partial or lump-sum payments in `customer_remittances` must be allocated across active `invoices` for that `customer_id` ordered strictly by:
  1. `i.effective_date ASC` (oldest invoice first),
  2. `CASE WHEN p.line_of_business = 'AUTO' THEN 1 WHEN p.line_of_business = 'HOMEOWNERS' THEN 2 END ASC`,
  3. `i.invoice_id ASC`.
- **Total Remittance Pool**: `SUM(amount)` from `customer_remittances` per `customer_id` before running cumulative invoice balance subtraction against `invoices` joined to `policies` (`p`, 3,804 rows).

## 3. Encodings & Eligibility

| Table / Column | Stored Value | Meaning | Counts in FIFO Allocation |
| --- | --- | --- | --- |
| `customer_remittances.payment_method` | `LOCKBOX_CHECK` | `lockbox_check` channel lump-sum payment | Yes |
| `customer_remittances.payment_method` | `BULK_EFT` | `ach_bulk_debit` channel lump-sum payment | Yes |
| `invoices.status` | `OPEN`, `PARTIAL`, `PAST_DUE` | Unsettled active receivables | Yes |
| `policies.line_of_business` | `AUTO` | Personal Auto policy (Priority 1 on date ties) | Yes |
| `policies.line_of_business` | `HOMEOWNERS` | Homeowners policy (Priority 2 on date ties) | Yes |

## 4. Reporting Caveats

- **Cartesian Duplication**: Never join `customer_remittances` directly to `invoices` on `customer_id` without pre-aggregating or window-allocating; doing so multiplies collected cash balances across every invoice for that customer.
- **Channel Separation**: `premium_payments` closes at `2026-08-28 11:54:56`, whereas `customer_remittances` captures batch window activity through `2026-08-28 14:57:09`.
- **Commission Statements**: `commission_statements` contains 0 rows at simulation timestamp `2026-08-28 14:00:00`; do not join it when auditing cash application.