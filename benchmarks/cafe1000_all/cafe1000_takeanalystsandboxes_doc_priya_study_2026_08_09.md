# Priya Loyalty Cohort Analysis Reference (sbx_priya)

## 1. Terminology

| Term | Definition |
| --- | --- |
| Cohort Member | Enrolled account in `loyalty_members` (800 members, all enrolled 2026-08-01). |
| Active Member | Member with recorded activity in `agg_loyalty_member_week` (198 active members for week 2026-08-08). |
| Loyalty Scan | Member terminal event recorded in `pos_loyalty_scans_raw` (1,811 rows). |
| Reward Redemption | Benefit redemption logged in `reward_redemptions` (97 rows). |

## 2. Metric Formulas

- **Cohort Weekly Spend** = SUM(`total_amount`) from `rpt_loyalty_cohorts_weekly`; outputs $10,126.25 across 1 weekly cohort row.
- **Customer Lifetime Value** = SUM(`spend_amount`) from `int_customer_ltv`; tracks 700 members totaling $1,811.00 (average $2.59 per member).
- **Redemption Rate** = COUNT(`redemption_id`) from `reward_redemptions` (97 rows) ÷ COUNT(`member_id`) from `loyalty_members` (800 rows); currently 0.1212 (12.1%).
- **Scan-to-Receipt Ratio** = COUNT(`scan_id`) from `pos_loyalty_scans_raw` (1,811 rows) ÷ COUNT(`receipt_id`) from `receipts` (6,854 rows); benchmark is 0.2642.

## 3. Status Encodings and Cohort Snapshots

| Stored Value | Meaning | Counts |
| --- | --- | --- |
| `sbx_priya_loyalty_cohort_v1` | Day 9 cohort table state as of 2026-08-09 14:00:00. | Yes (8 rows) |
| `sbx_priya_loyalty_cohort_v2` | Day 13 planned intermediate evaluation snapshot. | No (0 rows) |
| `sbx_priya_loyalty_cohort_v3` | Day 21 planned consolidated evaluation snapshot. | No (0 rows) |
| `ZREL` | Zero-spend or released account flag in `view_member_zrel_count_2026_08_09`. | No (1 row) |

## 4. Reporting Caveats

- Snapshots `sbx_priya_loyalty_cohort_v2` and `sbx_priya_loyalty_cohort_v3` contain 0 rows until scheduled pipeline intervals run on Days 13 and 21.
- `sbx_priya_npm_recon` contains 0 rows; net pour margin reconciliations cannot join against sandbox Priya tables.
- All 800 accounts in `loyalty_members` have acquisition timestamps restricted to `2026-08-01`.
- Raw scans (`pos_loyalty_scans_raw`: 1,811) exceed validated point lines (`fct_loyalty_points`: 448 rows on 2026-08-08) due to uncompleted orders.