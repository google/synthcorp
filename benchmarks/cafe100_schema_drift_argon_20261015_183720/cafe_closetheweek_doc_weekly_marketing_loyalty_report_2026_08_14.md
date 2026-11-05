# Marketing and Loyalty Report — Week Ending 2026-08-14

Reporting period `2026-08-08` to `2026-08-14` (as of `2026-08-14 16:00:00`): 1,483 weekly receipts (`$19,296.22` net sales, `$1,640.58` tax collected) out of 3,165 cumulative `receipts` (`$39,625.19` gross revenue, `$12.52` average ticket).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Registered Member | One of 100 rows in `loyalty_members` (cohort onboarded `2026-08-01`) assigned across 3 `loyalty_tiers`. |
| Point Activity | Any row in `loyalty_point_ledger` (2,012 cumulative rows). |
| Reward Redemption | A claimed loyalty offer in `reward_redemptions` (44 rows) linked to `loyalty_rewards` (1 row). |
| Promotion Redemption | A discount applied in `promotion_redemptions` (934 rows) across 2 `promotions`. |
| Gift Card Activity | Movements in `gift_card_transactions` (254 rows, `$5,701.55` gross, `$22.45` average) across 60 `gift_cards` created `2026-08-01`. |

## 2. Metrics & Formulas

- **Weekly Survey Response Rate** = `survey_responses_received` (6) ÷ weekly survey sends (30 members) = `0.2`. Cumulative `survey_responses` is 12 rows across 2 `customer_surveys` (`2026-08-07` to `2026-08-14`).
- **Weekly Net Sales** = `$19,296.22` across `receipt_count` = 1,483 (`tax_collected` = `$1,640.58`).
- **Campaign Reach** = 200 rows in `campaign_sends` generated from 1 row in `marketing_campaigns` (executed `2026-08-06`).
- **Weekly Close Cross-Checks** = `total_variance_cost` (`-$22,220.24`), `ap_invoices_paid` (14 of 28 cumulative `ap_payments` totaling `$15,306.29`), and `filters_changed` (2 of 4 cumulative `water_filter_changes`).

## 3. Daily View & Table Encodings

| Stored Object / Pattern | Meaning | Counts in Loyalty & Marketing |
| --- | --- | --- |
| `view_member_zrel_count_2026_08_08` .. `14` | Daily member `zrel` count view (renamed from `v_member_zrel_count_view_*` used `2026-08-01`..`07`). | Yes |
| `view_free_drink_count_2026_08_08` .. `14` | Daily free drink redemption count view (1 row/day). | Yes |
| `view_gc_reload_count_2026_08_08` .. `14` | Daily gift card reload count view (1 row/day). | Yes |
| `view_gc_spend_count_2026_08_08` .. `14` | Daily gift card spend count view (1 row/day). | Yes |
| `view_zvoid_count_2026_08_08` .. `14` | Daily voided transaction count view (60 cumulative `receipt_voids`). | No |
| `view_complaint_resolution_2026_08_09` & `13` | Complaint tracking views (1 row each; `2026-08-04` view recorded `$5.43`). | No |

## 4. Reporting Caveats

- Daily tracking views changed naming prefix on `2026-08-08` from `v_*_view_YYYY_MM_DD` to `view_*_YYYY_MM_DD` (and `v_void_count_view_*` became `view_zvoid_count_*`).
- `weekly_store_sales_summary` contains 2 rows covering `2026-08-01` to `2026-08-08`; for the week ending `2026-08-14`, query `view_weekly_close_overview_2026_08_14` or `daily_sales_summary` (28 rows, `2026-08-01` to `2026-08-14`).
- Exclude `__snapshot_receipt_lines_v1` (3,240 rows, `$13,807.00` gross) when aggregating live `receipt_lines` (6,198 rows, `$27,096.50` gross).