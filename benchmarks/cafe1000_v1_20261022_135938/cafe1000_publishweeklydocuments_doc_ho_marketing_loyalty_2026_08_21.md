# Head Office Marketing and Loyalty Report - Week Ending 2026-08-21 18:00:00

## 1. Terminology

| Term | Definition |
| --- | --- |
| Point Ledger Entry | An individual accrual or deduction event in `loyalty_point_ledger` (10,120 total rows). |
| Reward Redemption | An executed claim for a catalogue reward logged in `reward_redemptions` (218 total rows). |
| Promotion Scan | A campaign or coupon discount captured at POS in `pos_loyalty_scans_raw` (4,543 rows). |
| Retention Cohort | Weekly customer acquisition group tracked in `rpt_loyalty_cohorts_weekly` (13 weekly rows). |

## 2. Bespoke Metric Formulas and Thresholds

- **Points Burn Rate** = `SUM(points_redeemed)` ÷ `NULLIF(SUM(points_earned), 0)` read from `loyalty_point_ledger`; triggers an operational review if the weekly ratio exceeds 0.70.
- **Promotion Redemption Efficiency** = `COUNT(redemption_id)` from `promotion_redemptions` (4,652 rows) ÷ `NULLIF(COUNT(send_id), 0)` from `campaign_sends` (1,700 rows); target threshold is ≥ 2.50.
- **POS Member Penetration** = `COUNT(scan_id)` from `pos_loyalty_scans_raw` ÷ `NULLIF(COUNT(ticket_id), 0)` from `pos_tickets_raw` (14,372 rows); operational benchmark is 0.30.
- **Cohort Net Spend per Member** = `SUM(total_spend)` ÷ `COUNT(DISTINCT member_id)` read from `agg_loyalty_member_week`; flags cohort attrition if 14-day spend drops below $15.00.

## 3. Status Encodings

| Stored value | Meaning | Counts toward active retention |
| --- | --- | --- |
| `ACTIVE` | Member account active and eligible for ledger accruals in `loyalty_members`. | Yes |
| `ZREL` | Inactive zero-balance released member record flagged in audit views. | No |
| `PENDING` | Registered customer profile pending first POS scan or store transaction. | No |
| `SUSPENDED` | Account locked during customer service investigation in `zd_tickets`. | No |

## 4. Reporting Caveats

- `loyalty_members` registration timestamps end at 2026-08-18 10:00:00; member counts are frozen at 880 rows for the remainder of the week.
- Partitioned analytics table `fct_loyalty_points` spans only 20260808 to 20260820 (5,709 rows); transactions on 2026-08-21 must be read directly from `loyalty_point_ledger`.
- Attribution cannot be joined directly because `int_campaign_attribution` contains 0 rows; rely on `mkt_mart_promo_lift` (72 rows, $17,383.68 total lift).
- `rpt_loyalty_cohorts_weekly` represents exactly 13 cohorts totaling $138,910.89 in gross revenue (mean $10,685.45 per cohort record).