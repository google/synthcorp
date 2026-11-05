# Catering Proposal Reference: catering_proposal_2026-08-09 10:00:00

## 1. Terminology

| Term | Definition |
| --- | --- |
| Corporate Catering Account | Account stored in `catering_accounts` (3 rows total) authorized for master billing and terms. |
| Catering Proposal | Uncommitted schedule detailing headcount (21 guests) and 4 item selections prior to invoice generation. |
| Catering Cost Center | Operating cost unit from `cost_centers` (4 rows) assigned for ledger revenue and expense distribution. |
| Proposal Item Line | Scheduled catering item component mapped to product IDs prior to `catering_order_items` entry. |

## 2. Bespoke Metrics & Formulas

- **Per-Guest Spend** = `catering_orders.total_amount` ÷ `guest_count`; proposal benchmark is $8.93/guest ($187.50 total across 21 guests).
- **Line Item Total** = SUM(`catering_order_items.unit_price` × `catering_order_items.quantity`) reading `catering_order_items`.
- **Catering Allocated Revenue** = SUM(`journal_lines.credit`) WHERE `cost_center_id` matches the catering cost center and `gl_account_id` IN (revenue GL accounts).

## 3. Status Encodings

| Stored value | Meaning | Counts toward revenue |
| --- | --- | --- |
| `PROPOSED` | Formal catering proposal issued for 21 guests; awaiting agreement. | No |
| `CONFIRMED` | Event accepted by client; inventory held, awaiting fulfillment. | No |
| `FULFILLED` | Catering delivered; recognized in `catering_orders` and cost centers. | Yes |
| `CANCELLED` | Aborted prior to dispatch; no journal balance impact. | No |

## 4. Reporting Caveats

- As of simulation timestamp 2026-08-09 10:00:00, `catering_orders` contains 1 posted order ($187.50, date 2026-08-03) and 3 `catering_order_items` ($12.50); this 4-line proposal for 21 guests is pending fulfillment.
- Revenue recognition must map exclusively through `journal_lines` to the designated catering cost center among the 4 records in `cost_centers`.
- Catering invoicing is segmented from standard wholesale operations (`wholesale_invoices`: 85 rows, $25,500.00).