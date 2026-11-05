# Corporate Catering Proposal Reference (`catering_proposal_2026-08-06 11:00:00`)

Reference specifications for `catering_proposal_2026-08-06 11:00:00`, issued at `2026-08-06 11:00:00` for 1 of the 3 corporate `catering_accounts` (32 guests, 4 `menu_items`, billed under the `'catering'` cost center).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Corporate Account | One of 3 registered entities in `catering_accounts`. |
| Proposal Headcount | Fixed at 32 guests for `catering_proposal_2026-08-06 11:00:00`. |
| Proposal Assortment | 4 selected items from `menu_items` (16 total rows across 4 `menu_lines`). |
| Historical Order | The 1 fulfilled order in `catering_orders` (`2026-08-03`, $161.25 gross across 3 `catering_order_items`). |
| Cost Center | 1 of 4 rows in `cost_centers`; corporate events map to `'catering'`. |

## 2. Pricing & Billing Formulas

- **Catalog Unit Price Average** = `SUM(gross_amount) / COUNT(*)` on `menu_items` = $69.50 / 16 = $4.34 per item (historical price baseline in `menu_item_price_history`: 16 rows, $136.00 gross, $8.50 average).
- **Historical Catering Unit Sum** = `SUM(gross_amount)` on `catering_order_items` = $10.75 across 3 items ($3.58 average unit price).
- **Order-to-Unit Multiplier** = `catering_orders` gross ($161.25) ÷ `catering_order_items` gross ($10.75) = 15 units per line item.
- **Proposal Extended Total (32 Guests)** = `SUM(unit_price * 32)` across the 4 proposed `menu_items`; using the $4.34 `menu_items` average across 4 items yields $17.36 per guest ($555.52 for 32 guests).
- **Cost Center Budget Allocation** = `SUM(gross_amount) / COUNT(*)` on `budget_lines` = $36,100.00 / 4 = $9,025.00 average per cost center across 1 `budgets` record.

## 3. Cost Center & Account Encodings

| Stored Value / Table | Meaning | Counts Toward Catering GL |
| --- | --- | --- |
| `'catering'` (`cost_centers`) | Dedicated catering cost center (1 of 4 `cost_centers` rows). | Yes |
| `catering_orders` (1 row) | Executed catering order on `2026-08-03` ($161.25). | Yes |
| `catering_proposal_2026-08-06 11:00:00` | Unexecuted proposal for 32 guests and 4 `menu_items`. | No (until converted) |
| `online_orders` (143 rows) | Retail online orders ($1,148.25 gross, `2026-08-01` to `2026-08-06`). | No |
| `receipts` (1,358 rows) | POS register transactions ($16,970.66 gross, `2026-08-01` to `2026-08-06`). | No |

## 4. Reporting Caveats

- `catering_orders` contains 1 row ($161.25 on `2026-08-03`) with 3 `catering_order_items` rows; `catering_proposal_2026-08-06 11:00:00` (4 `menu_items`, 32 guests) is not yet posted to `catering_orders`.
- `journal_entries` (36 rows) and `journal_lines` (72 rows, $34,514.81 gross across 32 `gl_accounts`) only cover `2026-08-01` through `2026-08-05`; activity on `2026-08-06` is unposted.
- Modifiers (`modifier_options`: 8 rows, $0.62 average; `receipt_line_modifiers`: 2,032 rows, $1,230.70 gross) are tracked on POS `receipt_lines` (2,754 rows), not `catering_order_items`.