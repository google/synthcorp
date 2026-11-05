# Priya Loyalty Cohort Analysis Reference

## Terminology

| Term | Definition |
| --- | --- |
| Priya Cohort | Loyalty tracking slice stored across the `sbx_priya_loyalty_cohort_v1` table family. |
| Member ZREL | Loyalty profile flagged with zero-release status in daily audit views (`view_member_zrel_count_*` / `member_zrel_count_*`). |
| Cohort Spend | Aggregated sales volume recorded in `rpt_loyalty_cohorts_weekly`. |
| Earn Receipt | Point-eligible POS transaction recorded in `view_loyalty_earn_receipt_count_*` and `member_earn_receipt_count_*`. |

## Metrics

- **Weekly Cohort Gross Revenue** = SUM(`amount`) from `rpt_loyalty_cohorts_weekly`; totals $194,151.49 across 17 rows (average ticket $11,420.68).
- **Member Point Velocity** = COUNT(`ledger_id`) from `loyalty_point_ledger` (11,829 rows) ÷ COUNT(`member_id`) from `loyalty_members` (880 rows).
- **Reward Conversion Rate** = COUNT(`redemption_id`) from `reward_redemptions` (259 rows) ÷ COUNT(`reward_id`) from `loyalty_rewards` (1 catalog row).
- **Member Registration Ceiling** = COUNT(`member_id`) from `loyalty_members`; strictly 880 profiles across 3 loyalty tiers.

## Status Encodings

| Stored value | Meaning | Counts toward cohort |
| --- | --- | --- |
| `ZREL` | Verified loyalty member release status audited daily. | Yes |
| `ACTIVE` | Operational status across the 3 configured tiers in `loyalty_tiers`. | Yes |
| `ERROR` | Unresolved data processing issue logged in `wh_backfill_errors` (6 rows). | No |

## Reporting Caveats

- Sandbox model evolution is incomplete: `sbx_priya_loyalty_cohort_v1` contains 8 rows (created Day 9, 2026-08-09), while `sbx_priya_loyalty_cohort_v2` and `sbx_priya_loyalty_cohort_v3` contain 0 rows.
- Schema naming shifted between snapshots: Days 9 (2026-08-09) and 13 (2026-08-13) use prefix `view_member_zrel_count_*`, while Day 21 (2026-08-21) uses table `member_zrel_count_2026_08_21`.
- `loyalty_members` enrollment ends on 2026-08-18 10:00:00; cohorts evaluated on Day 21 (2026-08-21) reflect zero new member additions after Day 18.
- Weekly reporting in `rpt_loyalty_cohorts_weekly` and `rpt_loyalty_kpis_daily` is bounded between 2026-08-08 and 2026-08-24.