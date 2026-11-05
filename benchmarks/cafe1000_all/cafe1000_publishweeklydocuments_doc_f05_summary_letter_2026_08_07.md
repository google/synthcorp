# Franchisee f05 Weekly Pack Summary — Operational Reference

Franchisee `f05` operational and financial settlement reference for the week ending 2026-08-07 18:00:00 (active sales ledger: 2026-08-01 through 2026-08-06).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Weekly Pack | Consolidated franchisee pack recorded in `fr_f05_weekly_pack` (1 row). |
| Daily Sales Report | Operational day-close row in `fr_f05_daily_sales` (6 records, total $296.00). |
| Inventory Snapshot | Daily stock level logged in `fr_f05_daily_inventory` (36 records, 6 per day). |
| Royalty Obligation | Corporate assessment logged in `franchise_royalty_summary` ($5,120.00 per franchisee). |

## 2. Bespoke Metric Formulas and Thresholds

- **Weekly Net Sales** = SUM(`gross_sales` − `discounts`) from `fr_f05_daily_sales`; totals $296.00 over 6 days (mean $49.33/day).
- **Settlement Royalty Base** = Value in `franchise_royalty_summary.royalty_amount`; fixed assessment of $5,120.00 for `f05` against the $61,440.00 12-franchisee system total.
- **Receipt Entry Count** = COUNT(`sales_date`) in `fr_f05_daily_sales`; must equal 6 completed reporting entries for 2026-08-01 to 2026-08-06.
- **Inventory On Hand Tracking** = COUNT(`inventory_id`) in `fr_f05_daily_inventory`; requires exactly 36 item snapshots (6 daily rows across 6 operating days).

## 3. Status and Category Encodings

| Stored value | Meaning | Counts toward settlement |
| --- | --- | --- |
| `CLOSED` | Completed business day with submitted daily sales and labor in `fr_f05_daily_sales` (6 rows). | Yes |
| `GENERATED` | Weekly pack compiled in `fr_f05_weekly_pack` (1 row). | Yes |
| `PENDING_CUTOFF` | Activity between 2026-08-07 17:00:00 simulation time and 18:00:00 cutoff. | No |

## 4. Reporting Caveats

- Operating records in `fr_f05_daily_sales` span 2026-08-01 to 2026-08-06; sales for 2026-08-07 post-date the last batch and are unposted.
- Global table `franchise_weekly_packs` contains 0 rows; weekly pack reporting queries must target tenant table `fr_f05_weekly_pack`.
- Tables `franchise_fee_schedules` and `royalty_statements` contain 0 rows; fee audits rely strictly on `franchise_royalty_summary`.
- `view_weekly_franchise_compliance_2026_08_07` tracks 72 rows, corresponding exactly to 6 daily reports across all 12 franchise agreements established 2026-01-15.