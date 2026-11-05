# Head Office Marketing and Loyalty Report - Week Ending 2026-08-07 18:00:00

## Terminology

| Term | Definition |
| --- | --- |
| Loyalty Member | Account record in `loyalty_members` (800 total members, all enrolled 2026-08-01). |
| Point Ledger Entry | Point debit or credit transaction recorded in `loyalty_point_ledger` (3,978 rows). |
| Reward Redemption | Completed point burn in `reward_redemptions` (77 events against catalog reward 1). |
| Campaign Send | Outbound marketing message logged in `campaign_sends` (1,600 sends across 1 campaign). |

## Bespoke Metric Formulas and Thresholds

- **Member Scan Attach Rate** = `COUNT(pos_loyalty_scans_raw.scan_id)` ÷ `COUNT(receipts.receipt_id)`. Operational rate is 1,337 ÷ 5,320 (25.13%); minimum store target is 20.00%.
- **Promotion Redemption Intensity** = `COUNT(promotion_redemptions.redemption_id)` ÷ `COUNT(receipts.receipt_id)`. Yields 1,534 ÷ 5,320 (28.83%) across 2 active `promotions`.
- **Reward Burn Velocity** = `COUNT(reward_redemptions.id)` ÷ `COUNT(DISTINCT loyalty_members.member_id)`. Yields 77 ÷ 800 (9.63% member participation threshold).
- **Points Ledger Net Accrual Ratio** = `SUM(loyalty_point_ledger.points_earned)` ÷ `SUM(loyalty_point_ledger.points_redeemed)` across 3,978 ledger entries.

## Tier and Status Encodings

| Stored value | Meaning | Counts toward active retention |
| --- | --- | --- |
| `loyalty_tiers` (3 rows) | Configured membership tiers (Base, Silver, Gold). | Yes |
| `promotions` (2 rows) | Active corporate discount configurations (1,534 redemptions). | Yes |
| `loyalty_rewards` (1 row) | Single active redeemable reward item (77 redemptions). | Yes |
| `pos_loyalty_scans_raw` | In-store POS barcode scans (1,337 verified scans). | Yes |

## Reporting Caveats

- All 800 `loyalty_members` were created on 2026-08-01; cohort retention is bounded to Week 31 2026 and lacks historical tenure data.
- The single corporate campaign in `marketing_campaigns` executed exclusively on 2026-08-06 across 1,600 `campaign_sends` and 1,600 `klv_events`.
- Only 1 reward SKU exists in `loyalty_rewards`, restricting all 77 point redemptions to a single redemption category.
- `pos_loyalty_scans_raw` captures 1,337 scans out of 5,320 total receipts; missing member linkages treat transactions as anonymous counter sales.