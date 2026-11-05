# Franchisee Weekly Pack Summary — Franchisee f02

Operational reference note for franchisee f02 covering the weekly settlement cycle ending 2026-08-07 18:00:00 (data as of 2026-08-07 17:00:00).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Weekly Pack | Franchisee summary compilation stored in `fr_f02_weekly_pack` (1 row for the week). |
| Daily Sales Report | Day-level sales ledger in `fr_f02_daily_sales` (6 records, 2026-08-01 through 2026-08-06). |
| Inventory on Hand | Daily item-level closing balances logged in `fr_f02_daily_inventory` (36 records total). |
| Labor Log | Day-level store labor tracking stored in `fr_f02_daily_labor` (6 records). |

## 2. Bespoke Metric Formulas & Thresholds

- **Weekly Net Sales** = SUM(`gross_amount`) - SUM(`discount_amount`) - SUM(`refund_amount`) from `fr_f02_daily_sales`. Franchisee f02 gross revenue totals $320.00 across 6 operating days ($53.33 average ticket/day).
- **Royalty Base** = SUM(`royalty_base_amount`) in `fr_f02_daily_sales` subject to `franchise_agreements` terms executed 2026-01-15.
- **Receipt Count** = SUM(`receipt_count`) from `fr_f02_daily_sales` across the active reporting window 2026-08-01 to 2026-08-06.
- **Inventory on Hand Balance** = SUM(`closing_quantity`) in `fr_f02_daily_inventory` across 36 snapshots (6 items daily).
- **Weekly Settlement Net** = `net_sales` - `royalty_fee` - `marketing_fee` within `fr_f02_weekly_pack`.

## 3. Reporting Caveats

- `fr_f02_daily_sales` covers only 6 calendar dates (2026-08-01 through 2026-08-06); date 2026-08-07 has not posted prior to the 17:00:00 simulation timestamp.
- System-wide core table `franchise_weekly_packs` holds 0 rows; settlement queries must target `fr_f02_weekly_pack` directly.
- Franchisee f02 sales ($320.00) represent 7.81% of total network franchise sales reported in `franchise_daily_sales_reports` ($4,096.00 across 72 rows).
- Central `royalty_statements` and `royalty_statement_lines` contain 0 rows; franchise royalties rely on `franchise_royalty_summary` ($61,440.00 across 12 franchisees, averaging $5,120.00).