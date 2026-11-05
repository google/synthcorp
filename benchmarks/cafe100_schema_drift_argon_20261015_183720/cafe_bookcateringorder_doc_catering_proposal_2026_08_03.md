# Corporate Catering Proposal Reference (`catering_proposal_2026-08-03 11:00:00`)

Simulation timestamp: `2026-08-03 11:00:00`. Scope: 1 of 3 `catering_accounts`, 15 guests, 3 items selected from 16 `menu_items`, billed under the `'catering'` cost center (1 of 4 `cost_centers`).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Corporate Account | One of the 3 rows in `catering_accounts` eligible for proposal generation. |
| Proposal Item | One of 3 selected rows from `menu_items` (16 total rows across 4 `menu_lines`), scaled for 15 guests. |
| Active Price | Current item rate in `menu_items` ($69.50 total across 16 rows; average $4.34), distinct from `menu_item_price_history` ($136.00 total across 16 rows; average $8.50). |
| Catering Cost Center | The `'catering'` record within `cost_centers` (4 rows), linked to 1 `budgets` row and 4 `budget_lines` ($36,100.00 total; average $9,025.00). |

## 2. Pricing & Billing Formulas

- **Base Proposal Subtotal** = `15` (guests) × SUM(`menu_items` unit price) for the 3 selected items. Using the `menu_items` average of $4.34 across 3 items ($13.02 per guest) yields a baseline of $195.30.
- **Modifier Surcharge** = `15` × SUM(`modifier_options` price) where applicable. The 8 `modifier_options` across 3 `modifier_groups` total $4.95 (average $0.62; historical `receipt_line_modifiers` average $0.61 across 1,026 rows, totaling $623.70).
- **Historical Price Anchor** = SUM(`menu_item_price_history` amount) ÷ 16 = $8.50 average per item; proposals must read current `menu_items` ($4.34 average), never `menu_item_price_history`.
- **Budget Utilization** = Posted `'catering'` `journal_lines` ÷ $9,025.00 average allocation in `budget_lines` ($36,100.00 across 4 lines). Currently 28 `journal_lines` across 14 `journal_entries` (2026-08-01 to 2026-08-02) total $15,015.00 (average $536.25).

## 3. Cost Center & Order Encodings

| Stored Target / Value | Meaning | Counts Toward Revenue |
| --- | --- | --- |
| `'catering'` | Designated billing code in `cost_centers` (1 of 4 rows, mapped to 32 `gl_accounts`). | No (allocation tag) |
| `catering_orders` (0 rows) | Confirmed catering events; proposals do not insert rows until signed. | Yes, upon posting |
| `catering_order_items` (0 rows) | Line-level item commitments for confirmed `catering_orders`. | Yes, upon posting |

## 4. Reporting Caveats

- `catering_orders` and `catering_order_items` both hold 0 rows at `2026-08-03 11:00:00`; `catering_proposal_2026-08-03 11:00:00` is a pre-booking quote and is excluded from the 172 total executed transactions.
- Storefront `receipts` (693 rows, $8,675.24 gross, $12.52 average, 2026-08-01 to 2026-08-03) and `online_orders` (86 rows, $675.50 gross, $7.85 average) do not include corporate catering activity.
- `journal_entries` (14 rows) and `daily_sales_summary` (4 rows) are only posted through `2026-08-02`; same-day catering acceptances on `2026-08-03` will not appear in GL or summary tables until the next closing cycle.