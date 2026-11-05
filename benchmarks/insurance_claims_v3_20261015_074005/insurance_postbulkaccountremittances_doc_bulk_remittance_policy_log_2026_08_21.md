# Lockbox & Bulk EFT Cash Application Policy and Batch Audit Log (2026-08-21 14:00:00 to 2026-08-21 15:00:00)

## 1. Terminology

| Term | Definition |
| --- | --- |
| Coarse Remittance | A row in `customer_remittances` (69 rows, $71,443.78 gross, $1,035.42 average) recording an account-level lump-sum payment without an `invoice_id` foreign key. |
| Itemized Payment | A direct invoice-linked receipt in `premium_payments` (640 rows, $742,037.50 gross, $1,159.43 average). |
| Active Invoice | A row in `invoices` (3,742 rows, $3,933,891.74 gross, $1,051.28 average) eligible for cash allocation. |
| Batch Summary View | Weekly audit views tracking bulk remittances: `view_bulk_remittance_batch_summary_2026_08_07` (31 rows), `view_bulk_remittance_batch_summary_2026_08_14` (19 rows), and `view_bulk_remittance_batch_summary_2026_08_21` (19 rows). |

## 2. Cash Allocation Rules & Metrics

- **FIFO Allocation Order**: Unitemized partial or lump-sum cash in `customer_remittances` must be allocated across active invoices for that `customer_id` ordered strictly by `i.effective_date ASC`, then line of business priority (`p.line_of_business = 'AUTO'` before `p.line_of_business = 'HOMEOWNERS'`), then `i.invoice_id ASC`.
- **Eligible Invoice Filter**: Cash allocation applies only where `invoices.status IN ('OPEN', 'PARTIAL', 'PAST_DUE')` joined to `policies` (3,585 rows) on `policy_id`.

## 3. Encodings & Precedence

| Column | Stored Value | Meaning / Channel | Allocation / Inclusion Rule |
| --- | --- | --- | --- |
| `customer_remittances.payment_method` | `LOCKBOX_CHECK` | `lockbox_check` channel | Included in coarse remittance FIFO allocation |
| `customer_remittances.payment_method` | `BULK_EFT` | `ach_bulk_debit` channel | Included in coarse remittance FIFO allocation |
| `invoices.status` | `OPEN`, `PARTIAL`, `PAST_DUE` | Unpaid or partially paid active invoice | Eligible for cash application |
| `policies.line_of_business` | `AUTO` | Personal Auto policy | Priority 1 within same `i.effective_date` |
| `policies.line_of_business` | `HOMEOWNERS` | Homeowners policy | Priority 2 within same `i.effective_date` |

## 4. Reporting Caveats

- Never join `customer_remittances` directly to `invoices` on `customer_id` without first aggregating or running a windowed cumulative sum; doing so causes Cartesian duplication of collected cash balances across multiple invoices.
- `customer_remittances` spans `2026-08-07 14:01:54` to `2026-08-21 14:58:57` (69 rows across the three weekly batch views: 31 + 19 + 19 = 69), whereas `premium_payments` ends at `2026-08-21 11:59:55`.
- `invoices` and `policies` share the operational window `2025-08-02` to `2026-08-21` across 3,000 `customers`.