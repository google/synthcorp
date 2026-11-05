# Franchisee f10 Weekly Pack Summary (Week Ending 2026-08-07)

## 1. Terminology

| Term | Definition |
| --- | --- |
| Daily Sales Log | Record in `fr_f10_daily_sales` capturing daily gross receipts and sales aggregates. |
| Weekly Pack | Consolidated weekly franchisee reporting row in `fr_f10_weekly_pack`. |
| Inventory Snapshot | Observation row in `fr_f10_daily_inventory` tracking unit positions per item. |
| Royalty Assessment | Centralized contractual royalty obligation recorded in `franchise_royalty_summary`. |

## 2. Metrics & Formulas

- **Weekly Net Sales** = SUM(`gross_amount`) from `fr_f10_daily_sales`; totals $356.00 across 6 records (mean $59.33 per day).
- **Network Daily Average Benchmark** = SUM(`gross_amount`) / COUNT(`report_id`) from `franchise_daily_sales_reports`; totals $4,096.00 across 72 rows (mean $56.89).
- **Franchise Royalty Obligation** = SUM(`gross_amount`) from `franchise_royalty_summary`; evaluates to $5,120.00 per franchisee ($61,440.00 total across 12 franchisees).
- **Inventory Reporting Count** = COUNT(`inventory_id`) in `fr_f10_daily_inventory`; tracks exactly 36 item observation records for the weekly period.

## 3. Reporting Caveats

- As of the current simulation timestamp (2026-08-07 17:00:00), the operational cycle is 60 minutes short of the week ending timestamp (2026-08-07 18:00:00).
- Tables `fr_f10_daily_sales`, `fr_f10_daily_labor`, and `fr_f10_daily_inventory` span 2026-08-01 to 2026-08-06 (6 daily reporting cycles); intra-day entries for 2026-08-07 are not yet posted.
- The global table `franchise_weekly_packs` contains 0 rows; weekly pack artifacts are partitioned in `fr_f10_weekly_pack` (1 row).
- All 12 franchise records in `franchise_agreements` start on 2026-01-15; no fee modifications or renewal schedules have been logged.