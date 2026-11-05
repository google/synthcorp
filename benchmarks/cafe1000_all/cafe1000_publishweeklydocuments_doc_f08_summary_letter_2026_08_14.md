# Franchisee f08 Weekly Pack Summary Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| Weekly pack | Pre-aggregated franchise performance pack stored in `fr_f08_weekly_pack` (2 records). |
| Daily sales report | Store operational sales record in `fr_f08_daily_sales` (13 rows, $770.00 gross amount, $59.23 average ticket). |
| Inventory on hand | Position tracking recorded in `fr_f08_daily_inventory` (78 rows logged between 2026-08-01 and 2026-08-13). |
| Daily labor summary | Labor shift rollups stored in `fr_f08_daily_labor` (13 rows between 2026-08-01 and 2026-08-13). |

## 2. Bespoke Metric Formulas & Calculation Rules

- **Weekly net sales** = SUM(`gross_revenue`) - SUM(`refunds`) from `fr_f08_daily_sales`; totals $770.00 across 13 reporting dates (average daily amount $59.23) for franchisee f08.
- **Royalty base** = SUM(`net_sales`) from `fr_f08_daily_sales`; feeds into network-wide `franchise_royalty_summary` (24 rows, $125,040.00 gross amount, $5,210.00 average ticket).
- **Receipt count** = COUNT(`receipt_id`) from store POS tickets; network comparison benchmark in `franchise_daily_sales_reports` stands at 156 rows totaling $9,068.00 ($58.13 average ticket).
- **Inventory on hand** = SUM(`closing_quantity`) evaluated from `fr_f08_daily_inventory` across 78 recorded item snapshots.
- **Settlement summary** = SUM(`settlement_amount`) matching batch cards; network clearing in `card_settlements` contains 112 batches ($2,458.14) and mart `fct_card_settlements` has 48 rows ($1,173.82).

## 3. Reporting Caveats

- Simulation timestamp is 2026-08-14 17:00:00, exactly one hour before the week ending target 2026-08-14 18:00:00; sales for 2026-08-14 are not present in `fr_f08_daily_sales`.
- Source tables `fr_f08_daily_sales`, `fr_f08_daily_labor`, and `fr_f08_daily_inventory` cover only 2026-08-01 through 2026-08-13 (13 operational days).
- Compliance view `view_weekly_franchise_compliance_2026_08_14` contains 156 rows, aligning with the 156 rows in `franchise_daily_sales_reports` across all 12 agreements active since 2026-01-15.
- Central reporting tables `franchise_weekly_packs`, `royalty_statements`, and `royalty_statement_lines` contain 0 rows; summary reporting must read franchisee table `fr_f08_weekly_pack` directly.