# Marketing and Loyalty Report — Week Ending 2026-08-07

Period: `2026-08-01` to `2026-08-07` (as of `2026-08-07 16:00:00`). Summary metrics: `receipt_count` = 1,523, `net_sales` = $19,636.40, `tax_collected` = $1,669.74, `survey_responses_received` = 6.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Loyalty Member | One of 100 rows in `loyalty_members` (registered `2026-08-01`), categorized across 3 `loyalty_tiers`. |
| Point Ledger Entry | One of 1,090 rows in `loyalty_point_ledger` tracking points earned or redeemed. |
| Campaign Send | A targeted outreach row in `campaign_sends` (200 rows) linked to `marketing_campaigns` (1 row on `2026-08-06`). |
| Customer Survey | The single survey batch in `customer_surveys` (1 row on `2026-08-07`) sent to 30 members. |
| Gift Card Activity | Movements across 60 `gift_cards` recorded in `gift_card_transactions` (154 rows, $3,764.68 gross, $24.45 average). |

## 2. Metrics & Formulas

- **Survey Response Rate** = COUNT(`survey_responses`) ÷ 30 members surveyed. With 6 rows in `survey_responses`, the week ran at `0.2` (20.0%).
- **Promotion Attach Rate** = COUNT(`promotion_redemptions`) ÷ `receipt_count` (484 redemptions across 2 `promotions` ÷ 1,523 net receipts = 0.3178).
- **Reward Redemption Volume** = COUNT(`reward_redemptions`), totaling 22 redemptions against 1 configured offer in `loyalty_rewards`.
- **Net Receipt Count** = 1,596 gross `receipts` ($19,975.39 gross, $12.52 avg ticket) reduced by `receipt_voids` (29 rows) and non-qualifying tenders to yield 1,523 `receipt_count` (and 1,522 `receipt_payments` totaling $21,306.14).

## 3. Daily Audit View Encodings

| Stored View Prefix | Meaning | Counts Toward Loyalty Activity |
| --- | --- | --- |
| `v_member_zrel_count_view_` | Daily `zrel` member status audit (`2026_08_01`..`2026_08_07`, 7 views). | Yes |
| `v_free_drink_count_view_` | Daily free drink reward redemptions (`2026_08_01`..`2026_08_07`, 7 views). | Yes |
| `v_gc_reload_count_view_` | Daily gift card reload count (`2026_08_01`..`2026_08_07`, 7 views). | No |
| `v_gc_spend_count_view_` | Daily gift card spend count (`2026_08_01`..`2026_08_07`, 7 views). | No |
| `v_rem_pay_count_view_` | Daily remaining payment count (`2026_08_01`..`2026_08_07`, 7 views). | No |

## 4. Reporting Caveats

- `customer_surveys` holds 1 batch record (`2026-08-07`) rather than 30 individual send rows; use the fixed denominator of 30 when computing the `0.2` response rate from the 6 rows in `survey_responses`.
- All 100 `loyalty_members` and 60 `gift_cards` carry an initial creation date of `2026-08-01`; cohort queries cannot segment prior sign-up dates.
- `campaign_sends` (200 rows from `2026-08-06`) exceeds the 100 rows in `loyalty_members` due to multi-touch delivery; do not join 1:1 without deduplicating by member.
- `refunds` (1 row, $3.00) does not automatically reverse `loyalty_point_ledger` (1,090 rows) unless a corresponding debit entry is posted.