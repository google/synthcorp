# Franchisee F12 Weekly Pack Summary Reference

## Terminology

| Term | Definition |
| --- | --- |
| `fr_f12_daily_sales` | Daily store sales log for franchisee f12 (6 records, 2026-08-01 to 2026-08-06). |
| `fr_f12_daily_inventory` | Daily inventory balance entries for franchisee f12 (36 records, 6 per day). |
| `fr_f12_weekly_pack` | Weekly summary container table for franchisee f12 containing 1 completed pack row. |
| `franchise_royalty_summary` | Corporate royalty tracking ledger containing 12 franchisee records totaling $61,440.00. |

## Bespoke Metric Formulas

- **Weekly Net Sales** = SUM(`amount`) in `fr_f12_daily_sales`; equals $368.00 across 6 days, averaging $61.33 per reported day.
- **Royalty Assessment Base** = `franchise_royalty_summary`.`amount`; franchisee network averages $5,120.00 per franchisee across 12 franchisees ($61,440.00 total).
- **Inventory On Hand Items** = COUNT(`item_id`) in `fr_f12_daily_inventory`; equals 36 recorded lines across the 6 operational days.
- **Daily Sales Report Network Total** = SUM(`amount`) in `franchise_daily_sales_reports`; equals $4,096.00 across 72 records (6 per franchisee), averaging $56.89 per report.

## Reporting Caveats

- Operational logs for franchisee f12 (`fr_f12_daily_sales`, `fr_f12_daily_labor`, `fr_f12_daily_inventory`) cover 2026-08-01 through 2026-08-06; sales for 2026-08-07 are not yet posted as of 2026-08-07 17:00:00.
- Consolidated `franchise_weekly_packs` has 0 rows; weekly pack figures for f12 must be queried directly from `fr_f12_weekly_pack` (1 row).
- Tables `royalty_statements` and `royalty_statement_lines` contain 0 rows; settlement validation relies on `franchise_royalty_summary` (12 rows).
- Full franchise compliance checks in `view_weekly_franchise_compliance_2026_08_07` track 72 submitted daily reports across all 12 franchise territories.