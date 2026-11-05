# Cash Handling and Void Policy

## 1. Terminology

| Term | Definition |
| --- | --- |
| Counter Register | One of the 2 physical point-of-sale terminals in `registers`. |
| Register Session | An open-to-close drawer shift logged in `register_sessions`. |
| Daily Reconciliation | The 2:00 PM daily audit matching `cash_drawer_counts` against system expected cash in `register_reconciliations`. |
| Pre-Settlement Void | An order cancelled before payment (`status_code = 'ZVOID'`), logged in `receipt_voids`. |
| Post-Settlement Refund | A settled order reversed after payment, logged in `refunds`. |

## 2. Metrics & Reconciliation Formulas

- **Gross Receipts (Ex-Voids)** = `SUM(subtotal)`, `SUM(tax_amount)`, or `SUM(total_amount)` from `receipts` WHERE `status_code != 'ZVOID'`.
- **Expected Session Cash** = Opening drawer float + `SUM(receipt_payments.amount)` WHERE tender is `cash` − `SUM(refunds.amount)` for cash refunds during the `register_sessions` window.
- **Cash Over/Short** = Counted cash in `cash_drawer_counts` − Expected Session Cash, recorded in `register_reconciliations` at 14:00 (2:00 PM) daily.
- **Void Audit Completeness** = Every `receipts` row with `status_code = 'ZVOID'` must join 1:1 to `receipt_voids` with a non-null `voided_ts`, `void_reason`, and authorizing `employee_id` (from the 14 active staff in `employees`).

## 3. Tender & Status Encodings

| Table / Column | Stored Value | Meaning | Counts Toward Revenue |
| --- | --- | --- | --- |
| `receipts.status_code` | `'ZVOID'` | Guest cancelled order before payment; `payment_method` is `NULL`. | No |
| `receipt_payments` | `cash` | Physical currency tendered at counter register. | Yes |
| `receipt_payments` | `card` | Credit/debit card tender; settles via `card_settlements`. | Yes |
| `receipt_payments` | `gift_card` | Redemption against the 60 issued cards in `gift_cards` (`gift_card_transactions` volume: 60, total: $2,150.00, avg: $35.83). | Yes |

## 4. Reporting Caveats

- **Unfiltered `receipts` sums inflate revenue**: `'ZVOID'` receipts retain their rung-up `receipt_lines` and non-zero `subtotal`, `tax_amount`, and `total_amount` for audit trail purposes. Always filter `status_code != 'ZVOID'` or inner-join `receipt_payments`.
- **Zero-row pre-open state**: As of simulation timestamp `2026-08-01 04:00:00` (prior to the 05:30 and 06:00 `shift_templates` start times), `register_sessions`, `receipts`, `receipt_lines`, `receipt_payments`, `receipt_voids`, `refunds`, `cash_drawer_counts`, and `register_reconciliations` all contain 0 rows.
- **Loyalty & payment exclusions on voids**: `'ZVOID'` receipts generate no `receipt_payments` row and award no points in `loyalty_point_ledger` (currently 100 rows across 100 `loyalty_members`).
- **Refunds vs. Voids**: Post-settlement reversals populate `refunds` and do not change `receipts.status_code` to `'ZVOID'`.