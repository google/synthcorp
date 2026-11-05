# Franchisee f06 Weekly Pack & Settlement Reference

Operational reference for franchisee `f06` weekly settlement pack generation for week ending 2026-08-14 18:00:00 (as of simulation timestamp 2026-08-14 17:00:00).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Weekly Pack | Periodic franchisee reporting bundle stored in `fr_f06_weekly_pack` (2 rows recorded). |
| Royalty Base | Net sales total reported in `fr_f06_daily_sales` feeding `franchise_royalty_summary`. |
| Daily Inventory Count | SKU-level on-hand tracking in `fr_f06_daily_inventory` (78 rows total; 6 lines per reporting day). |
| Labor Log | Daily franchisee staffing entries stored in `fr_f06_daily_labor` (13 rows total). |

## 2. Bespoke Metric Formulas and Thresholds

- **Weekly Gross Sales** = SUM(`Gross Revenue/Amount`) across `fr_f06_daily_sales` for 2026-08-01 through 2026-08-13; evaluates to $746.00 across 13 recorded daily files.
- **Average Daily Sales Ticket** = Total daily sales amount divided by transaction count in `fr_f06_daily_sales`, tracking at $57.38 per reporting date.
- **Daily Inventory Tracking Target** = 6 distinct inventory records per store day in `fr_f06_daily_inventory` (78 total records over 13 days).
- **System Royalty Benchmark** = Average row amount in `franchise_royalty_summary`, pacing at $5,210.00 across 24 summary records ($125,040.00 total volume).

## 3. Status Encodings

| Stored Value | Meaning | Counts Toward Settlement |
| --- | --- | --- |
| `ACTIVE` | Agreement effective as of 2026-01-15 (`franchise_agreements`, 12 rows). | Yes |
| `FILED` | Completed report record in `fr_f06_daily_sales` (13 rows). | Yes |
| `GENERATED` | Summary pack record populated in `fr_f06_weekly_pack` (2 rows). | Yes |
| `PENDING` | Missing or unposted sales date in franchisee daily pipeline. | No |

## 4. Reporting Caveats

- Operating window in `fr_f06_daily_sales` spans 2026-08-01 to 2026-08-13; sales for 2026-08-14 remain unposted at the 17:00:00 snapshot.
- Raw tables `franchise_weekly_packs`, `royalty_statements`, and `franchise_fee_schedules` contain 0 rows; summary reporting draws directly from `fr_f06_weekly_pack` and `fr_f06_daily_sales`.
- Network-wide daily sales reports across all 12 franchisees total 156 records, summing to $9,068.00 (average $58.13 per store-day).
- Compliance verification relies on `view_weekly_franchise_compliance_2026_08_14` (156 rows, covering 13 days across 12 franchisees).