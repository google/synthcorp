# Corporate Catering Proposal Reference (`catering_proposal_2026-08-13 11:00:00`)

Simulation timestamp: `2026-08-13 11:00:00`. Scope: 3 `catering_accounts`, 2 historical `catering_orders` (`2026-08-03` to `2026-08-06`, $761.25 gross revenue, $380.62 average ticket), and 7 `catering_order_items` ($29.50 sum of unit prices, $4.21 average).

## 1. Terminology

| Term | Definition |
| --- | --- |
| `catering_proposal_2026-08-13 11:00:00` | Uncommitted corporate quote for 1 of the 3 `catering_accounts`, covering 29 guests and 5 `menu_items`. |
| Corporate Account | One of 3 rows in `catering_accounts` eligible for invoice billing. |
| Catering Catalog | The 16 active `menu_items` ($69.50 total catalog price, $4.34 average) across 4 `menu_lines`. |
| `'catering'` Cost Center | One of 4 `cost_centers` (4 `budget_lines` totaling $36,100.00, $9,025.00 average). |

## 2. Proposal Pricing & Metrics

- **Proposal Line Subtotal** = `catering_order_items.quantity` × `catering_order_items.unit_price` for each of the 5 selected `menu_items` across 29 guests.
- **Historical Order Value** = SUM(`total_amount`) in `catering_orders` ($761.25 across 2 orders; $380.62 average ticket).
- **Historical Item Unit Price** = AVG(`unit_price`) in `catering_order_items` ($4.21 across 7 rows; $29.50 gross sum), below the `menu_items` catalog average of $4.34 and `menu_item_price_history` average of $8.50 (16 rows, $136.00 sum).
- **Per-Guest Proposal Allocation** = Proposed `total_amount` ÷ `guest_count` (where `guest_count` = 29).

## 3. Billing & Cost Center Encodings

| Stored Value / Table | Meaning | Counts Toward Revenue |
| --- | --- | --- |
| `'catering'` (`cost_centers`) | Designated cost center for corporate catering ledger allocation. | Yes (upon posting to `journal_lines`) |
| `catering_orders` | 2 confirmed orders (`2026-08-03` to `2026-08-06`), $761.25 total. | Yes |
| `catering_proposal_2026-08-13 11:00:00` | Draft quote for 29 guests and 5 items at `2026-08-13 11:00:00`. | No (until converted to `catering_orders`) |

## 4. Reporting Caveats

- Proposals (`catering_proposal_2026-08-13 11:00:00`) do not increment `catering_orders` (currently 2 rows) or `catering_order_items` (currently 7 rows) until signed.
- Corporate catering revenue ($761.25) is tracked in `catering_orders`, separate from POS `receipts` (2,959 rows, $37,102.78) and `online_orders` (319 rows, $2,559.50).
- `catering_order_items` gross amount ($29.50 across 7 rows) sums unit prices only; multiply by item quantity to reconcile to the $761.25 `catering_orders` total.
- General ledger postings to the `'catering'` cost center lag order timestamps: `journal_entries` (86 rows) and `journal_lines` (172 rows, $79,563.00) are posted through `2026-08-12`.