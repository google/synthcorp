# Catering Proposal Reference — catering_proposal_2026-08-21 10:00:00

## Terminology

| Term | Definition |
| --- | --- |
| Corporate Catering Account | Commercial entity registered in `catering_accounts` (3 rows total). |
| Catering Proposal | Pre-order quote specifying planned headcount and menu lines prior to posting to `catering_orders`. |
| Proposed Selection | Line item specifying menu choices and quantities for the scheduled booking (6 line items for 39 guests). |
| Catering Cost Center | Organizational unit within `cost_centers` (4 rows total) designated for dedicated event revenue recognition. |

## Bespoke Metrics

- **Per-Guest Proposal Value** = SUM(`line_total`) ÷ `guest_count`, where `guest_count = 39` across the 6 proposed line items.
- **Proposed Line Subtotal** = `quantity` × `unit_price`, evaluated across proposed selections prior to insertion into `catering_order_items`.
- **Catering Cost Center Revenue Share** = SUM(`credit_amount`) WHERE `cost_center_id` matches catering center ÷ SUM(`credit_amount`) across all 4 `cost_centers` in `journal_lines`.
- **Historical Average Order Benchmark** = SUM(`total_amount`) ÷ COUNT(`order_id`) across table `catering_orders` (3 rows total, $961.75 gross revenue, $320.58 average ticket).

## Status Encodings

| Stored value | Meaning | Counts toward revenue |
| --- | --- | --- |
| `PROPOSED` | Formal document drafted (e.g., catering_proposal_2026-08-21 10:00:00); pending client authorization. | No |
| `CONFIRMED` | Contract signed; kitchen capacity reserved for 39 guests. | No |
| `FULFILLED` | Catering delivered; finalized record posts to `catering_orders`. | Yes |
| `CANCELLED` | Proposal or contract terminated; zero revenue allocated. | No |

## Reporting Caveats

- As of simulation timestamp `2026-08-21 10:00:00`, table `catering_orders` contains 3 executed orders (spanning `2026-08-03` to `2026-08-15`) and 12 items in `catering_order_items`; proposal `catering_proposal_2026-08-21 10:00:00` is uncommitted pipeline and must not be joined to completed order counts.
- Revenue recognition journal entries must post strictly against the dedicated catering cost center out of the 4 defined in `dim_cost_center` / `cost_centers`.
- Proposed pricing must derive from base prices in `menu_items` (16 rows) rather than `tmp_menu_reprice_20260810` (6 rows).
- Do not mix catering order lines into retail `receipt_lines` (40,515 rows) or B2B `wholesale_order_lines` (309 rows); catering runs strictly under separate reporting lines.