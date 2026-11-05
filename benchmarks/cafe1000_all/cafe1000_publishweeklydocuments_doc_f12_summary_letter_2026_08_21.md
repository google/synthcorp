# Franchisee Weekly Pack Reference: Franchisee f12

## Terminology

| Term | Definition |
| --- | --- |
| Weekly Pack | Published weekly settlement extract in `fr_f12_weekly_pack` (3 historical rows). |
| Daily Sales Report | Audited register sales in `fr_f12_daily_sales` (20 rows, $1,196.00 gross revenue). |
| Daily Inventory | Stock snapshot ledger in `fr_f12_daily_inventory` (120 tracking rows). |
| Daily Labor | Shift labor tracking in `fr_f12_daily_labor` (20 tracking rows). |

## Metric Formulas and Thresholds

- **Weekly Net Sales**: SUM(`gross_sales` − `discounts`) from `fr_f12_daily_sales`. Franchisee f12 accumulated total is $1,196.00 across 20 daily reports (average ticket $59.80).
- **Royalty Base**: Net sales evaluated per terms in `franchise_agreements` (signed 2026-01-15). Network-wide royalty summaries aggregate in `franchise_royalty_summary` (36 rows, $188,220.00 total, average $5,228.33).
- **Inventory On Hand**: COUNT(`item_id`) recorded in `fr_f12_daily_inventory`. Holds 120 SKU snapshot rows spanning 2026-08-01 through 2026-08-20.
- **Settlement Summary**: SUM(`settlement_amount`) from `card_settlements`. Network volume is 168 records totaling $3,984.28 (average $23.72); warehouse table `fct_card_settlements` tracks 104 rows ($2,652.24).

## Status and Table Encodings

| Stored entity / view | Meaning | Counts toward settlement |
| --- | --- | --- |
| `fr_f12_weekly_pack` | Published weekly pack summaries (3 rows) | Yes |
| `fr_f12_daily_sales` | Validated daily register reports (20 rows) | Yes |
| `view_weekly_franchise_compliance_2026_08_21` | Compliance audit check records (240 rows) | No |
| `view_weekly_inventory_variance_2026_08_21` | Weekly physical stock variance checks (24 rows) | No |

## Reporting Caveats

- Operating sales in `fr_f12_daily_sales` cover 2026-08-01 through 2026-08-20; transactions for 2026-08-21 post after the 18:00:00 cutoff.
- The central table `franchise_weekly_packs` has 0 rows; queries must read directly from franchisee partition `fr_f12_weekly_pack`.
- Global table `franchise_daily_sales_reports` contains 240 rows totaling $13,976.00 (average $58.23) across all 12 franchisees.
- `view_weekly_sales_summary_2026_08_21` contains 3 aggregated rows and does not isolate franchisee-level net sales.