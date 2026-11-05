# Franchisee f11 Weekly Pack Summary — W/E 2026-08-14

Reference data for franchisee `f11` weekly performance pack, covering daily sales, labor, and inventory across the operational period ending 2026-08-14 18:00:00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Franchisee Daily Report | Record in `fr_f11_daily_sales` logging daily net sales, ticket counts, and settlement figures. |
| Royalty Base | Net sales amount reported in `fr_f11_daily_sales` eligible for franchise fee assessment. |
| Inventory Position | Ingredient and finished stock on hand recorded in `fr_f11_daily_inventory`. |
| Daily Labor Log | Store-level shift hours and staffing counts recorded in `fr_f11_daily_labor`. |

## 2. Metrics & Formulas

- **Weekly Net Sales** = `SUM(sales_amount)` across `fr_f11_daily_sales`. Total for the 13 recorded days (2026-08-01 to 2026-08-13) is $762.00, averaging $58.62/day across 13 records.
- **Royalty Base** = Evaluated directly against `fr_f11_daily_sales` revenue ($762.00 cumulative; system network royalty summary across all 24 records totals $125,040.00).
- **Daily Ticket Average** = `sales_amount` / daily transaction count, matching the $58.62 mean ticket rate.
- **Weekly Pack Count** = 2 completed weekly pack summary records logged in `fr_f11_weekly_pack`.

## 3. Entity & Activity Allocations

| Table | Record Count | Total Value | Operational Date Range |
| --- | --- | --- | --- |
| `fr_f11_daily_sales` | 13 | $762.00 | 2026-08-01 to 2026-08-13 |
| `fr_f11_daily_labor` | 13 | N/A | 2026-08-01 to 2026-08-13 |
| `fr_f11_daily_inventory` | 78 | N/A | 2026-08-01 to 2026-08-13 |
| `fr_f11_weekly_pack` | 2 | N/A | Cycle ending 2026-08-14 |

## 4. Reporting Caveats

- Operating window for `fr_f11_daily_sales` spans 2026-08-01 through 2026-08-13; sales for 2026-08-14 are unfinalized as of the 17:00:00 simulation cutoff.
- Table `franchise_weekly_packs` contains 0 rows at corporate root; queries must source franchisee-specific table `fr_f11_weekly_pack` (2 rows).
- Root compliance view `view_weekly_franchise_compliance_2026_08_14` contains 156 rows covering all 12 franchise agreements (agreements signed 2026-01-15).
- Card settlements network-wide logged 112 batches ($2,458.14 gross) with no pending chargebacks.