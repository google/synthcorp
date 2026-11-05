# Franchisee f02 Weekly Pack Summary Reference

## Terminology

| Term | Definition |
| --- | --- |
| Weekly Pack | Dossier table `fr_f02_weekly_pack` containing 4 weekly summary records. |
| Daily Sales Report | Daily POS submission in `fr_f02_daily_sales` (27 records, 2026-08-01 through 2026-08-27). |
| Royalty Base | Net sales derived from valid receipts under `franchise_agreements` (12 active network agreements). |
| Inventory Position | Stock on hand ledger tracked in `fr_f02_daily_inventory` (162 records through 2026-08-27). |

## Metrics and Formulas

- **Weekly Net Sales** = SUM(`gross_sales` - `discounts`) from `fr_f02_daily_sales`; cumulative monthly gross is $1,542.00 over 27 records with average ticket $57.11.
- **Network Royalty Base** = SUM(`net_sales`) from `franchise_daily_sales_reports` across all 12 franchisees ($18,732.00 gross over 324 records, average ticket $57.81).
- **Franchise Royalty Assessment** = SUM(`royalty_amount`) from `franchise_royalty_summary` ($248,880.00 total across 48 records, average $5,185.00).
- **Settlement Balance** = SUM(`statement_amount`) from `royalty_statements` (12 records totaling $0.00 gross).

## Status Encodings

| Stored value | Meaning | Counts toward royalty |
| --- | --- | --- |
| `ACTIVE` | Agreement in force since 2026-01-15 across all 12 franchise territories. | Yes |
| `POSTED` | Daily store reports finalized in `fr_f02_daily_sales` (27 operational rows). | Yes |
| `RECALC` | July royalty restatement staging rows in `tmp_royalty_recalc_july` (12 records). | No |

## Reporting Caveats

- Central `franchise_weekly_packs` has 0 rows; summary generation reads directly from franchisee partition `fr_f02_weekly_pack` (4 rows).
- Daily operational records (`fr_f02_daily_sales`, `fr_f02_daily_labor`, `fr_f02_daily_inventory`) end at 2026-08-27; transactions for 2026-08-28 are not posted prior to the 17:00:00 simulation cut-off.
- Tables `royalty_statement_lines`, `marketing_fund_contributions`, and `franchise_fee_schedules` have 0 rows; itemized fee schedules evaluate to zero.
- Franchise compliance monitoring in `view_weekly_franchise_compliance_2026_08_28` tracks exactly 324 records across all 12 franchisee networks.