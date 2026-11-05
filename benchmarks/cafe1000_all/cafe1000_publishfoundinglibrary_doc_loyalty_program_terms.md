# Loyalty Program Terms & Conditions Reference

Operational configuration as of 2026-08-01 04:00:00 across 3 `loyalty_tiers`, 800 `loyalty_members`, and 800 initial `loyalty_point_ledger` records.

## 1. Terminology

| Term | Definition |
| --- | --- |
| ZREL | Eligible standard retail register sales transaction qualifying for loyalty point accrual. |
| Tier Multiplier | Tier-specific multiplier assigned to eligible spend across the 3 defined `loyalty_tiers`. |
| Eligible Redemption | Points-based redemption item configured in `loyalty_rewards` (1 active reward catalog item). |
| Birthday Perk | Annual reward issued to active members on their birth month; tracked separately from spend points. |
| Campaign Promotion | Targeted point multiplier or bonus rule configured in `promotions` (1 active promotion). |

## 2. Bespoke Metric Formulas and Thresholds

- **Accrual Points** = `FLOOR(receipt_lines.net_amount * loyalty_tiers.accrual_rate)` WHERE `transaction_type = 'ZREL'`; written to `loyalty_point_ledger.points_delta`.
- **Active Point Balance** = SUM(`loyalty_point_ledger.points_delta`) per `member_id`; decremented upon insert to `reward_redemptions`.
- **Redemption Eligibility** = Evaluated when `Active Point Balance` >= `loyalty_rewards.points_cost` for 1 available reward.
- **Birthday Perk Eligibility** = Member record in `loyalty_members` must have `is_active = true` and birth month matching calendar execution date.

## 3. Status and Tier Encodings

| Stored value | Meaning | Accrues points |
| --- | --- | --- |
| `ZREL` | Standard retail register sale eligible for accrual. | Yes |
| `BRONZE` | Base tier (tier 1 of 3 `loyalty_tiers`); base accrual rate. | Yes |
| `SILVER` | Elevated tier (tier 2 of 3 `loyalty_tiers`); enhanced multiplier. | Yes |
| `GOLD` | Premium tier (tier 3 of 3 `loyalty_tiers`); maximum multiplier. | Yes |
| `ACTIVE` | Member status in `loyalty_members` eligible for campaign bonuses. | Yes |

## 4. Reporting Caveats

- As of 2026-08-01, exactly 800 members and 800 ledger rows are loaded; `reward_redemptions` has 0 rows and `promotion_redemptions` has 0 rows.
- Only transactions tagged `ZREL` earn accruals; gift card loads (`gift_card_transactions` = 480 records, $18,225.00) are excluded from point accrual.
- Exactly 1 active promotion is configured in `promotions`; stackable points must not duplicate base `ZREL` accruals without an explicit campaign ID link.
- Point redemptions cannot exceed ledger balance; negative ledger balances are strictly invalid.