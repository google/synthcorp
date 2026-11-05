# Catering Proposal Reference — 2026-08-03 10:00:00

## 1. Terminology

| Term | Definition |
| --- | --- |
| Corporate Catering Account | An enterprise entity recorded in `catering_accounts` (3 active rows). |
| Catering Proposal | Pre-order quote specifying headcounts (15 guests) across proposed selections (3 line items). |
| Catering Cost Center | Designated accounting destination among the 4 `cost_centers` for revenue recognition. |
| Proposal Stage | Uncommitted specification; strictly distinct from executed `catering_orders` (0 rows). |

## 2. Metrics

- **Per-Guest Proposal Rate** = SUM(`proposed_amount`) ÷ 15 guests across the 3 proposed line items.
- **Cost Center Allocation** = SUM(`amount`) from `journal_lines` filtered by the catering cost center ID across eligible `cost_centers` (4 rows total).
- **Proposal Order Conversion** = COUNT(`catering_orders.order_id`) ÷ COUNT(proposals); baseline sits at 0.00 as `catering_orders` contains 0 rows.

## 3. Status Encodings

| Stored value | Meaning | Counts toward revenue |
| --- | --- | --- |
| `PROPOSAL` | Quoted catering schedule (15 guests, 3 line items); uncommitted. | No |
| `CONFIRMED` | Signed catering contract awaiting service delivery. | No |
| `FULFILLED` | Delivered event; recognized in catering cost center via `journal_entries`. | Yes |

## 4. Reporting Caveats

- As of 2026-08-03 10:00:00, `catering_orders` and `catering_order_items` both contain 0 rows; proposal quotes must not be aggregated into realized sales.
- Revenue allocation must map directly to the single catering cost center out of the 4 defined in `cost_centers`.
- Proposals apply strictly to the 3 registered `catering_accounts`; do not link to standard retail registers or wholesale accounts.
- The 3 proposed selections do not trigger inventory depletion or stock movements until conversion into active orders.