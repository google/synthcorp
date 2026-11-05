# Priya Loyalty Cohort Analysis Reference

## Terminology

| Term | Definition |
| --- | --- |
| Cohort Member | Account in `loyalty_members` (880 rows, registered 2026-08-01 through 2026-08-18 10:00:00). |
| V1 Cohort Table | Baseline cohort partition `sbx_priya_loyalty_cohort_v1` containing 8 stored rows. |
| Weekly Activity | Member rollup in `agg_loyalty_member_week` (2,423 rows, 2026-08-08 to 2026-08-19). |
| Redemption | Burn record in `reward_redemptions` (218 rows) drawing against `loyalty_point_ledger` (10,120 rows). |

## Bespoke Metric Formulas

- **Cohort Gross Spend** = SUM(`gross_amount`) from `rpt_loyalty_cohorts_weekly` ($138,910.89 total across 13 rows, averaging $10,685.45).
- **Cohort Weekly Retention** = COUNT(DISTINCT `agg_loyalty_member_week.customer_id`) ÷ 880 total cohort accounts in `loyalty_members`.
- **Ledger Ingestion Rate** = COUNT(`fct_loyalty_points.point_id`) (5,709 rows) ÷ COUNT(`loyalty_point_ledger.point_id`) (10,120 rows).
- **Reward Redemption Ratio** = COUNT(`reward_redemptions.redemption_id`) (218 rows) ÷ COUNT(DISTINCT `loyalty_members.member_id`) (880 rows).

## Status and Category Encodings

| Stored value | Meaning | Counts toward cohort |
| --- | --- | --- |
| `ZREL` | Released member state monitored in `member_zrel_count_2026_08_21` | Yes |
| `loyalty_tiers` (3 rows) | Three operational loyalty tiers in `dim_loyalty_tier` | Yes |
| `receipt_voids` (316 rows) | Voided tickets; excludes underlying spend from retention calculations | No |

## Reporting Caveats

- Snapshot evolution across versions: `sbx_priya_loyalty_cohort_v1` holds 8 rows, whereas `sbx_priya_loyalty_cohort_v2` and `sbx_priya_loyalty_cohort_v3` contain 0 rows as of 2026-08-21 14:00:00.
- Customer base expansion: `dim_customer_old` contains 800 accounts; Day 13 and Day 21 analyses must join `dim_customer` or `loyalty_members_v1` to capture all 880 members.
- Aggregation window lag: `agg_loyalty_member_week` ends on 2026-08-19; transactions from 2026-08-20 and 2026-08-21 are unaggregated.
- Inactive recon artifacts: `sbx_priya_npm_recon` contains 0 rows; reconciliation figures must derive directly from `fct_loyalty_points` and `rpt_loyalty_cohorts_weekly`.