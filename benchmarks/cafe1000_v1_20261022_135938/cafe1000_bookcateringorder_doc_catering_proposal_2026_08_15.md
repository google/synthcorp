# Catering Proposal & Revenue Recognition Reference

## Terminology

| Term | Definition |
| --- | --- |
| Catering Account | Commercial entity record in `catering_accounts` (3 corporate accounts tracked). |
| Proposal Document | Unexecuted quote record `catering_proposal_2026-08-15 10:00:00` for corporate billing. |
| Guest Count | Billed attendee volume (17 guests) driving bulk item batch multipliers. |
| Catering Cost Center | Dedicated allocation unit in `cost_centers` (4 cost centers total) capturing departmental revenue. |

## Bespoke Metric Formulas

- **Proposed Order Value** = SUM(`unit_price` * `quantity`) evaluated across 5 proposed line items in `catering_order_items`.
- **Per-Guest Allocation** = SUM(`catering_orders.total_amount`) / 17 guests; benchmarked against historical catering average ticket of $285.38.
- **Cost Center Allocation Rate** = `journal_lines.amount` / `catering_orders.total_amount` where `journal_lines.cost_center_id` matches the catering cost center.
- **Historical Catering Order Average** = SUM(`catering_orders.total_amount`) / COUNT(`catering_orders.id`), equaling $285.38 ($570.75 total across 2 orders).

## Status Encodings

| Stored value | Meaning | Counts toward revenue |
| --- | --- | --- |
| `PROPOSAL` | Draft quote staged at 2026-08-15 10:00:00; awaiting client signature. | No |
| `CONFIRMED` | Executed corporate contract; kitchen preparation scheduled. | No |
| `FULFILLED` | Delivered catering order (2 historical orders between 2026-08-03 and 2026-08-09). | Yes |
| `CANCELLED` | Rescinded corporate order; zero liability posted. | No |

## Reporting Caveats

- `catering_proposal_2026-08-15 10:00:00` is a proposal; do not recognize its 5 line items as earned revenue until transition to `FULFILLED`.
- Current realized database catering totals reflect exactly 2 orders ($570.75 gross) and 7 order items ($30.75 gross); proposals are tracked outside `fct_receipts`.
- All journal lines recognizing catering revenue must map to the designated catering cost center among the 4 records in `dim_cost_center`.
- Operational history for executed catering orders spans 2026-08-03 through 2026-08-09; proposal recognition applies to future reporting periods.