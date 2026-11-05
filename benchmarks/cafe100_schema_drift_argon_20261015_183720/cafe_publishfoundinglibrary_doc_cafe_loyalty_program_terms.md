# Loyalty Program Terms and Promotions Guide

Database state as of `2026-08-01 04:00:00`: 3 `loyalty_tiers`, 100 `loyalty_members` (enrolled `2026-08-01`), 100 `loyalty_point_ledger` rows, 1 `promotions` row, 1 `loyalty_rewards` row, 0 `receipts`, 0 `receipt_lines`, 0 `promotion_redemptions`, and 0 `reward_redemptions`.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Enrolled Member | Customer row in `loyalty_members` (100 rows) assigned to one of 3 `loyalty_tiers`. |
| Base Points | Points earned on `receipts.subtotal` for settled counter sales (`ZREL`) by enrolled members. |
| Promotional Campaign | Rule in `promotions` (1 row) logged via `promotion_redemptions` (0 rows); awards bonus points only, never reducing item or receipt prices. |
| Free Drink Reward | The 100-point catalog item in `loyalty_rewards` (1 row) redeemed via `reward_redemptions` (0 rows). |

## 2. Metrics and Redemption Formulas

- **Member Point Balance** = `SUM(loyalty_point_ledger.points_delta)` per member across all ledger entries (100 rows at baseline).
- **Base Point Accrual** = Derived from `receipts.subtotal` where status is `ZREL` and `member_id` is populated in `receipts`.
- **100-Point Free Drink Redemption** = Posts `points_delta = -100` in `loyalty_point_ledger`, inserts 1 row in `reward_redemptions`, and records a `ZREL` beverage line in `receipt_lines` where `discount_amount` equals the full line price (`line_total = 0.00`).
- **Promotional Bonus** = Positive `points_delta` in `loyalty_point_ledger` linked to `promotion_redemptions`; generates $0.00 in `receipt_lines.discount_amount`.

## 3. Status and Catalog Encodings

| Stored value | Meaning | Counts toward points & redemptions |
| --- | --- | --- |
| `ZREL` | Settled counter sale status on `receipts` and `receipt_lines`. | Yes |
| `100` (points) | Redemption threshold in `loyalty_rewards` (1 row) for a free beverage. | Yes |

## 4. Reporting Caveats

- All `receipt_lines.discount_amount > 0` on `ZREL` lines trace exclusively to `reward_redemptions` (100-point free drink), never to `promotions` or `promotion_redemptions`.
- At `2026-08-01 04:00:00`, the 100 rows in `loyalty_point_ledger` reflect initial enrollment entries (`2026-08-01`) for the 100 `loyalty_members`, as `receipts`, `promotion_redemptions`, and `reward_redemptions` have 0 rows.
- Menu catalog holds 16 `menu_items` across 4 `menu_lines` (total base prices $69.50, average $4.34) and 8 `modifier_options` across 3 `modifier_groups`.