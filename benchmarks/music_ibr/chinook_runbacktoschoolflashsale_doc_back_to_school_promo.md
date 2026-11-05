# Back to School Featured-Collection Promotion — Reference Note

Day 40 campaign on `2026-09-09` (`12:00:00` to `17:59:59`). Database state across the operational window (`2026-08-01 05:30:34` to `2026-09-09 21:00:08`): 87 `customer` rows, 571 `invoice` rows, 1,783 `invoice_line` rows, 642 `track` rows, and 59 `album` rows.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Back to School Blast | Customer email blast and featured-collection promotion active on `2026-09-09` from `12:00:00` to `17:59:59`. |
| Eligible Recipient | Open, non-QA `customer` account (`email` NOT LIKE `'closed-%'` AND `email` NOT LIKE `'qa-canary-%'`). |
| Featured Collection | Promoted `album` and `track` records sold at standard catalog `unit_price` with no discount. |

## 2. Metrics & Attribution Rules

- **Campaign Window Filter** = `invoice.invoice_date` BETWEEN `'2026-09-09 12:00:00'` AND `'2026-09-09 17:59:59'`.
- **Eligible Audience Filter** = `customer.email` NOT LIKE `'closed-%'` AND `customer.email` NOT LIKE `'qa-canary-%'`.
- **Promotional Line Price** = `invoice_line.unit_price` equals `track.unit_price` (0% discount; catalog average `unit_price` is $1.06 across 642 tracks totaling $679.58).
- **Cumulative Gross Revenue** = $1,880.17 across 571 `invoice` records ($3.29 average ticket) and 1,783 `invoice_line` records ($1.05 average line amount).

## 3. Account Email Encodings

| Stored value pattern | Meaning | Counts toward campaign audience & revenue |
| --- | --- | --- |
| `closed-%` | Closed customer account in `customer.email`. | No |
| `qa-canary-%` | Internal QA test account in `customer.email`. | No |
| All other `email` values | Open, standard customer account (from 87 total `customer` rows). | Yes |

## 4. Reporting Caveats

- **No schema promo flags:** Neither `invoice` nor `invoice_line` contains a promotional flag or campaign code column; attribution relies strictly on the `2026-09-09 12:00:00` to `17:59:59` timestamp window and eligible `customer` filter.
- **No price variance:** Because featured items are billed at standard catalog `unit_price`, promotional sales cannot be isolated by querying for `invoice_line.unit_price < track.unit_price`.
- **Post-window activity:** The `invoice` table includes records up to `2026-09-09 21:00:08`; transactions after `17:59:59` fall outside the promotion window.
- **Executed transactions:** Total executed system transactions across the simulation stand at 235.