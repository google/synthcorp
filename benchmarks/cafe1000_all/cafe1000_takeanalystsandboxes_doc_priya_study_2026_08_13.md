# Priya Loyalty Cohort Analysis Reference

## Terminology

| Term | Definition |
| --- | --- |
| Cohort Member | Customer enrolled in `loyalty_members` (800 rows established 2026-08-01). |
| Earn Scan | POS checkout matched to a member profile via `pos_loyalty_scans_raw` (2,709 rows). |
| Cohort v1 Baseline | Initial analysis table `sbx_priya_loyalty_cohort_v1` storing 8 cohort summary rows. |
| Reward Claim | Completed reward exchange recorded in `reward_redemptions` (137 rows). |

## Bespoke Metrics

- **Weekly Cohort Spend** = SUM(`total_spend`) in `rpt_loyalty_cohorts_weekly` across active weeks ($48,678.72 gross across 5 records, avg ticket $9,735.74).
- **Member Retention Rate** = COUNT(DISTINCT `customer_id` in `agg_loyalty_member_week`, 971 member-weeks) ÷ 800 enrolled `loyalty_members`.
- **Loyalty Scan Rate** = COUNT(`scan_id` from `pos_loyalty_scans_raw`, 2,709) ÷ COUNT(`receipt_id` from `receipts`, 9,885).
- **Reward Burn Ratio** = COUNT(`redemption_id` in `reward_redemptions`, 137) ÷ COUNT(`point_id` in `loyalty_point_ledger`, 6,524).

## Status Encodings

| Stored value | Meaning | Counts |
| --- | --- | --- |
| `ZREL` | Zero-spend/dormant enrolled member tracked in `view_member_zrel_count_2026_08_08` through `08_13`. | Excluded from active cohorts |
| `ACTIVE` | Member assigned to one of 3 tiers in `dim_loyalty_tier`. | Counts |
| `REDEEMED` | Verified reward voucher execution in `reward_redemptions`. | Counts |

## Reporting Caveats

- Sandbox table `sbx_priya_loyalty_cohort_v1` contains 8 rows; iterations `sbx_priya_loyalty_cohort_v2` and `sbx_priya_loyalty_cohort_v3` remain unpopulated (0 rows).
- Production warehouse table `rpt_loyalty_cohorts_weekly` covers only the 2026-08-08 through 2026-08-12 operational window (5 records total).
- Activity aggregations `int_loyalty_activity` and `agg_loyalty_member_week` both align at exactly 971 rows.
- Archive loyalty points (`fct_loyalty_points_2026_05`, `fct_loyalty_points_2026_06`, `fct_loyalty_points_2026_07`) hold exactly 4,426 rows per monthly partition and must not be blended into current `fct_loyalty_points` (2,147 rows).