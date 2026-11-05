# Head Office Marketing and Loyalty Report - Week Ending 2026-08-28 18:00:00

## Terminology

| Term | Definition |
| --- | --- |
| Loyalty Member | Individual profile registered in `loyalty_members` (880 total rows). |
| Reward Redemption | Claim transaction recorded in `reward_redemptions` (289 total rows). |
| Promotion Redemption | Offer utilization entry logged in `promotion_redemptions` (6,168 total rows). |
| Campaign Send | Outbound message logged in `campaign_sends` (1,700 total rows across 2 marketing campaigns). |

## Metric Formulas and Thresholds

- **Promotion Lift Revenue** = SUM(`mkt_mart_promo_lift.gross_revenue`); evaluated across 176 rows, benchmark total is $28,705.14.
- **Weekly Loyalty Cohort Spend** = SUM(`rpt_loyalty_cohorts_weekly.gross_revenue`); evaluated across 20 rows, benchmark total is $228,014.51.
- **Attributed Campaign Revenue** = SUM(`int_campaign_attribution.gross_revenue`); single execution on 2026-08-21 benchmarked at $673.56.
- **Redemption Ratio** = COUNT(`reward_redemptions.id`) ÷ COUNT(`loyalty_point_ledger.id`); evaluates 289 redemptions against 13,125 ledger entries.

## Status Encodings

| Stored Value | Meaning | Counts Toward Redemptions |
| --- | --- | --- |
| `ZREL` | Zero-redemption member release state flagged in daily audit views. | No |
| `ACTIVE` | Valid enrollment in `loyalty_members` eligible for point accrual. | Yes |
| `REDEEMED` | Settled transaction in `reward_redemptions`. | Yes |

## Reporting Caveats

- `marketing_campaigns` spans 2026-08-06 to 2026-08-21 09:00:00 with only 2 campaigns; dispatches after 2026-08-21 contain 0 rows.
- Member enrollments in `loyalty_members` conclude on 2026-08-18 10:00:00; cohorts for late August report zero new additions.
- Reporting mart `fct_campaign_sends` covers exactly 100 rows on 2026-08-21, filtering out the remaining 1,600 sends present in raw `campaign_sends`.
- Points activity in `fct_loyalty_points` is partitioned from 2026-08-08 through 2026-08-27 (8,715 rows); pre-August 8 events reside in monthly archive tables.