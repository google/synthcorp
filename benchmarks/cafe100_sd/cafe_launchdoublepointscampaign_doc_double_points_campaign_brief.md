# Marketing Campaign Brief: Loyalty Double Points Campaign

Effective `2026-08-06`, the 9-day Loyalty Double Points Campaign (Days 6–14, `2026-08-06` to `2026-08-14`) launches, replacing the Founding Club Bonus (`promotions` holds 2 rows total; `marketing_campaigns` holds 1 row starting `2026-08-06`).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Enrolled Member | One row in `loyalty_members` (100 rows, all enrolled `2026-08-01` across 3 `loyalty_tiers`). |
| Omni-Channel Outreach | Dual dispatch across email and SMS to all 100 members, generating 200 rows in `campaign_sends` (1 row per member per channel). |
| Settled Counter Receipt | A `receipts` row with `status_code = 'ZREL'` linked to a `loyalty_members` record. |
| Double Points Award | 1x base points plus 1x bonus points recorded in `promotion_redemptions` and `loyalty_point_ledger`. |

## 2. POS Accounting & Metric Formulas

- **Campaign Outreach Volume** = `COUNT(*)` from `campaign_sends` = `COUNT(loyalty_members)` × 2 channels = 200 sends.
- **Qualifying Campaign Traffic** = `COUNT(*)` from `receipts` WHERE `status_code = 'ZREL'` AND member link is present (tracked daily in `v_member_zrel_count_view_2026_08_01` through `2026_08_05`).
- **Bonus Point Accrual** = 1x additional points on qualifying `ZREL` counter receipts, logged as 1 row in `promotion_redemptions` (356 historical rows) and 1 corresponding row in `loyalty_point_ledger` (828 historical rows) with `entry_type = 'bonus'`.
- **Price Integrity Rule** = Point multipliers never alter `menu_items` (16 rows, $4.34 average), `receipt_lines` (2,319 rows, $9,902.25 gross), or `receipts` (1,145 rows, $14,277.74 gross, $12.47 average ticket).

## 3. Status and Type Encodings

| Table / Column | Stored Value | Meaning | Counts Toward Bonus Points |
| --- | --- | --- | --- |
| `receipts.status_code` | `'ZREL'` | Settled counter receipt | Yes (if linked to a loyalty member) |
| `loyalty_point_ledger.entry_type` | `'bonus'` | Promotional 1x extra points entry | Yes (matches 1 row in `promotion_redemptions`) |

## 4. Reporting Caveats

- At `2026-08-06 05:00:00`, the 200 `campaign_sends` rows and 1 `marketing_campaigns` row are posted, while `receipts` (1,145 rows), `promotion_redemptions` (356 rows), and `loyalty_point_ledger` (828 rows) reflect Days 1–5 (`2026-08-01` to `2026-08-05`) Founding Club Bonus activity.
- `online_orders` (120 rows, $941.25 gross) and `catering_orders` (1 row, $161.25 gross) are excluded; only settled counter receipts (`status_code = 'ZREL'`) qualify.
- Excluded from point accrual: `receipt_voids` (17 rows) and `refunds` (1 row, $3.00).