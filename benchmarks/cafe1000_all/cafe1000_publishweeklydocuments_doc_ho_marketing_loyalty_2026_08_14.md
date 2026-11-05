# Head Office Marketing and Loyalty Report - Week Ending 2026-08-14 18:00:00

## Terminology

| Term | Definition |
| --- | --- |
| Loyalty Member | Account record in `loyalty_members` (800 profiles registered 2026-08-01). |
| Point Ledger Entry | Point accrual or burn record in `loyalty_point_ledger` (6,946 total rows) or `fct_loyalty_points` (2,546 rows). |
| Reward Redemption | Point exchange event in `reward_redemptions` (147 transactions across 1 reward in `loyalty_rewards`). |
| Campaign Send | Outbound message logged in `campaign_sends` (1,600 rows linked to 1 campaign in `marketing_campaigns`). |

## Metric Formulas

- **Member Reward Rate** = COUNT(`reward_redemptions.redemption_id`) ÷ COUNT(DISTINCT `loyalty_members.member_id`); reads 147 redemptions against 800 members.
- **Weekly Cohort Gross Revenue** = SUM(`rpt_loyalty_cohorts_weekly.gross_amount`); yields $57,648.51 across 6 records (2026-08-08 to 2026-08-13, average ticket $9,608.08).
- **Promotion Lift Revenue** = SUM(`mkt_mart_promo_lift.lift_amount`); yields $3,659.04 across 16 rows (average $228.69) for 2026-08-12 to 2026-08-13.
- **Loyalty Scan Penetration** = COUNT(`pos_loyalty_scans_raw.scan_id`) ÷ COUNT(`receipts.receipt_id`); reads 2,923 raw scans against 10,627 store receipts.

## Status Encodings

| Stored value | Meaning | Counts toward reporting |
| --- | --- | --- |
| `ZREL` | Released member account state validated daily in `view_member_zrel_count_*`. | Yes |
| `ACTIVE` | Active membership standing in `dim_loyalty_tier` (3 tiers configured). | Yes |
| `REDEEMED` | Fully executed promo or reward claim in `promotion_redemptions` (3,072 rows). | Yes |

## Reporting Caveats

- Current reporting window for `rpt_loyalty_cohorts_weekly` and `fct_loyalty_points` covers 2026-08-08 to 2026-08-13, preceding the 2026-08-14 17:00:00 simulation cutoff.
- Historical monthly loyalty points partitions (`fct_loyalty_points_2026_05`, `fct_loyalty_points_2026_06`, `fct_loyalty_points_2026_07`) hold exactly 4,426 rows each and must not be aggregated into current weekly runs.
- Promotion lift data in `mkt_mart_promo_lift` covers only 16 rows across 2026-08-12 and 2026-08-13.
- Marketing campaign sends in `campaign_sends` (1,600 sends) and `marketing_campaigns` (1 record) represent activity dated 2026-08-06.