# Franchisee f07 Weekly Pack Reference (Week Ending 2026-08-07)

## Terminology

| Term | Definition |
| --- | --- |
| Weekly Pack | Consolidated franchisee statement stored in `fr_f07_weekly_pack` (1 row). |
| Daily Sales Report | Day-level performance report in `fr_f07_daily_sales` (6 records, 2026-08-01 through 2026-08-06). |
| Royalty Base | Net sales total qualifying for corporate assessment under `franchise_agreements` (executed 2026-01-15). |
| Daily Inventory Snap | Tracked item counts recorded in `fr_f07_daily_inventory` (36 records, 6 items across 6 days). |

## Metric Formulas and Thresholds

- **Weekly Net Sales**: SUM(`gross_amount`) from `fr_f07_daily_sales` = $344.00 total across 6 reporting days (average ticket/report = $57.33).
- **System Royalty Pool**: Benchmark against `franchise_royalty_summary` volume of 12 records totaling $61,440.00 (average $5,120.00 per franchisee).
- **Daily Labor Log Compliance**: COUNT(`records`) in `fr_f07_daily_labor` = 6 records, matching the 6 sales reporting dates.
- **Inventory Coverage Count**: COUNT(`records`) in `fr_f07_daily_inventory` = 36 records; threshold requires exactly 6 item counts per operational day.

## Status and Category Encodings

| Stored value | Meaning | Included in settlement |
| --- | --- | --- |
| `f07` | Identifier for target franchisee entity in `franchisees`. | Yes |
| `2026-01-15` | Contract effective date for active `franchise_agreements` and `franchise_territories`. | Yes |
| `America/Los_Angeles` | POS and operating store time zone applied across daily summaries. | Yes |

## Reporting Caveats

- Operating logs for `fr_f07_daily_sales` span 2026-08-01 through 2026-08-06; 2026-08-07 has 0 daily sales records as of simulation time 2026-08-07 17:00:00.
- Central ledger tables `royalty_statements`, `royalty_statement_lines`, and `franchise_fee_schedules` contain 0 rows; royalty figures reference `franchise_royalty_summary`.
- Enterprise table `franchise_weekly_packs` holds 0 rows; summary letter metrics must query `fr_f07_weekly_pack` directly.
- Prior cycle staging table `ext_royalty_statements_july` contains 0 rows for historical comparative variance.