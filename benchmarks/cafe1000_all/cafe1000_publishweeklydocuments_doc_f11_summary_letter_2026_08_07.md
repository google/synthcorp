# Franchisee f11 Weekly Pack Summary Reference (Week Ending 2026-08-07)

## 1. Terminology

| Term | Definition |
| --- | --- |
| Tenant Weekly Pack | Isolated weekly summary record stored in `fr_f11_weekly_pack` (1 row). |
| Daily Sales Log | Daily transactional summary in `fr_f11_daily_sales` (6 records, 2026-08-01 to 2026-08-06). |
| Daily Inventory Log | Daily ingredient/supply stock snapshots in `fr_f11_daily_inventory` (36 records, 6 per day). |
| Central Daily Sales | Network-wide daily franchise sales reports stored in `franchise_daily_sales_reports` (72 rows total). |

## 2. Bespoke Metrics & Formulas

- **Franchisee Net Sales**: SUM(`sales_amount`) from `fr_f11_daily_sales` = $380.00 across 6 days (2026-08-01 to 2026-08-06), averaging $63.33 per day.
- **Average Network Daily Franchise Ticket**: SUM(`gross_amount`) / COUNT(`report_id`) from `franchise_daily_sales_reports` = $56.89 ($4,096.00 total across 72 reports).
- **Network Royalty Allocation**: SUM(`royalty_amount`) from `franchise_royalty_summary` = $61,440.00 across 12 franchisees (benchmark average $5,120.00 per franchisee).
- **Daily Inventory Tracking Density**: COUNT(`inventory_id`) in `fr_f11_daily_inventory` = exactly 36 records across the 6-day cycle.
- **Labor Activity Records**: COUNT(`labor_id`) from `fr_f11_daily_labor` = 6 records (1 per active reporting day).

## 3. Reporting Caveats

- `fr_f11_daily_sales` and `fr_f11_daily_inventory` only span 2026-08-01 through 2026-08-06; 2026-08-07 contains 0 records prior to simulation cutoff at 17:00:00.
- Central table `franchise_weekly_packs` has 0 rows; weekly rollups for franchisee f11 must be queried directly from `fr_f11_weekly_pack`.
- Central billing tables `franchise_fee_schedules`, `royalty_statements`, and `royalty_statement_lines` contain 0 rows; use `franchise_royalty_summary` (12 rows) for gross settlement baseline comparisons.
- All 12 franchise agreements in `franchise_agreements` share an identical effective start date of 2026-01-15.