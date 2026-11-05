# Double Points Loyalty Campaign — Operational Reference

## Terminology

| Term | Definition |
| --- | --- |
| Double Points Campaign | 23-day loyalty promotion launched 2026-08-06 via email and sms channels, replacing Founding Club Bonus. |
| Bonus Ledger Entry | Secondary accrual row written to `loyalty_point_ledger` granting an additional 1x point match on qualified spend. |
| Qualifying Receipt | Completed transaction in `receipts` with an attached member identifier from `loyalty_members`. |

## Bespoke Metric Formulas & Thresholds

- **Base Points Earned** = FLOOR(`receipts.total_amount`) where $1.00 = 1 base point, logged in `loyalty_point_ledger.points`.
- **Campaign Bonus Points** = FLOOR(`receipts.total_amount`) logged as an additional record in `loyalty_point_ledger` where `entry_type = 'bonus'`.
- **Channel Delivery Volume** = COUNT(`campaign_sends.id`) across email and sms channels; expected volume is 1,600 sends across 800 `loyalty_members`.
- **Loyalty Scan Rate** = COUNT(`pos_loyalty_scans_raw.scan_id`) ÷ COUNT(`receipts.receipt_id`); tracks member identification at tender.

## Channel & Ledger Encodings

| Stored value | Meaning | Counts for 2x bonus |
| --- | --- | --- |
| `bonus` | Promotional campaign match entry in `loyalty_point_ledger` | Yes |
| `earn` | Standard base purchase points accrual | Baseline only |
| `email` | Outbound broadcast type in `klv_campaign_messages` (1 of 2 campaign messages) | Yes |
| `sms` | Outbound broadcast type in `klv_campaign_messages` (1 of 2 campaign messages) | Yes |

## Reporting Caveats

- Historical ledger entries (2,996 rows between 2026-08-01 and 2026-08-05) belong to Founding Club Bonus and must not be restated under 2x rules.
- Transactions logged in `receipt_voids` (75 rows) and `refunds` (8 rows, $24.00) are excluded from bonus point issuance.
- Sends are partitioned strictly across 1,600 `klv_profiles` targeting 800 enrolled `loyalty_members` across 3 `loyalty_tiers`.
- Receipts without a corresponding loyalty scan (1,114 total scans recorded in `pos_loyalty_scans_raw`) earn zero base or bonus points.