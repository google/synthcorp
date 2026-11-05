# Chinook Customer Account Closure & Soft-Delete Anonymization Policy (`doc_chinook_account_closure_policy.md`)

As of 2026-08-09 09:00:00, the database contains 64 `customer` rows, 8 `employee` rows, 140 `invoice` rows ($519.06 gross revenue, $3.71 average ticket, 2026-08-01 05:30:34 to 2026-08-09 18:40:56), and 494 `invoice_line` rows ($1.05 average amount).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Closed Account | A `customer` row anonymized in place upon closure request; never physically deleted so `invoice` rows keep foreign key integrity on `customer_id`. |
| Active Customer | A `customer` row that has not undergone soft-delete anonymization. |
| Agent Book | The set of active customers assigned to an `employee` via `customer.support_rep_id`. |

## 2. Anonymization & Status Encodings

| Column | Stored Value (Closed Account) | Meaning & Retention Rule | Counts as Active |
| --- | --- | --- | --- |
| `first_name` | `'Closed'` | Overwritten personal identifier. | No |
| `last_name` | `'Account'` | Overwritten personal identifier. | No |
| `email` | `'closed-<customer_id>@chinook.invalid'` | Matches `email LIKE 'closed-%@chinook.invalid'`. | No |
| `address`, `phone`, `postal_code` | `NULL` | Cleared contact details. | No |
| `city`, `state`, `country`, `support_rep_id` | Original values | Retained intact for historical and regional reporting. | N/A |

## 3. Metrics & Identification Rules

- **Closed Account Filter** = `email LIKE 'closed-%@chinook.invalid'` OR (`first_name = 'Closed'` AND `last_name = 'Account'`).
- **Active Customer Count** = `COUNT(customer_id)` from `customer` WHERE `email NOT LIKE 'closed-%@chinook.invalid'` AND NOT (`first_name = 'Closed'` AND `last_name = 'Account'`).
- **Support Rep Agent Book Size** = Active Customer Count grouped by `support_rep_id`.
- **Historical Store Revenue** = `SUM(total)` across all 140 `invoice` rows ($519.06), including invoices linked to closed `customer_id` records.

## 4. Reporting Caveats

- Never execute `DELETE FROM customer`; physical deletion breaks foreign key integrity on historical `invoice` rows.
- Closed accounts cannot make new purchases, but all past invoices remain valid and count toward store and regional revenue.
- Always exclude closed accounts from active-customer counts and `support_rep_id` agent book totals, even though `support_rep_id` remains populated on the anonymized row.