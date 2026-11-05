# Priya Loyalty Cohort Reference Note

## Terminology

| Term | Definition |
| --- | --- |
| `ZREL` | Zero-redemption loyalty status monitored via daily views (`view_member_zrel_count_*`). |
| Loyalty Member | Account in `loyalty_members`; exactly 800 base members enrolled on 2026-08-01. |
| Earn Receipt | Point-accruing transaction tracked via `view_loyalty_earn_receipt_count_*`. |
| Reward Redemption | Completed loyalty burn event recorded in `reward_redemptions` (176 total rows). |

## Bespoke Metric Formulas

- **Cohort Gross Spend** = SUM(`receipt_payments.amount`) joining `receipts.customer_id` to cohort members.
- **Weekly Cohort Spend** = SUM(`rpt_loyalty_cohorts_weekly.gross_revenue`) across reporting weeks ($86,521.26 total across 9 rows, averaging $9,613.47 per record).
- **Redemption Attainment** = COUNT(`reward_redemptions.redemption_id`) ÷ COUNT(DISTINCT `loyalty_members.customer_id`) based on 176 redemptions across 800 members.
- **Loyalty Activity Depth** = COUNT(`fct_loyalty_points.point_id`) ÷ COUNT(DISTINCT `loyalty_members.customer_id`) (3,809 point ledger records between 2026-08-08 and 2026-08-16).

## Status and Tier Encodings

| Stored Value | Meaning | Counts Toward Cohort Spend |
| --- | --- | --- |
| `ZREL` | Inactive/zero-redemption member flag recorded in daily audit views. | Yes |
| `dim_loyalty_tier` | 3 defined loyalty tier configurations in `loyalty_tiers` and tier history. | Yes |
| Active Activity | Member records captured in `int_loyalty_activity` / `agg_loyalty_member_week` (1,738 rows). | Yes |

## Reporting Caveats

- Sandbox table `sbx_priya_loyalty_cohort_v1` contains 8 rows; sandbox iterations `sbx_priya_loyalty_cohort_v2`, `sbx_priya_loyalty_cohort_v3`, and `sbx_priya_npm_recon` contain 0 rows as of 2026-08-17 14:00:00.
- All 800 members in `loyalty_members` were created on 2026-08-01; cohort progression across Days 9, 13, and 21 measures re-engagement rather than new member intake.
- POS loyalty scan ingestion filters drop raw inputs: `pos_loyalty_scans_raw` logs 3,599 rows, whereas `stg_pos_loyalty_scans` retains only 2,025 rows.
- Weekly reporting table `rpt_loyalty_cohorts_weekly` is bounded between 2026-08-08 and 2026-08-16; it does not capture earlier August transactions.