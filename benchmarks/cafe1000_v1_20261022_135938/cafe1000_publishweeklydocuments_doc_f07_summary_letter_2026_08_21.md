# Franchisee f07 Weekly Pack Reference

Operational window 2026-08-01 to 2026-08-20; evaluation cut-off for week ending 2026-08-21 18:00:00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Weekly Pack | Weekly store aggregation recorded in `fr_f07_weekly_pack` (3 historical rows). |
| Daily Sales Report | POS-transmitted day report in `fr_f07_daily_sales` (20 rows, $1,104.00 gross revenue). |
| Royalty Base | Net sales subject to franchise fee assessment under agreement dated 2026-01-15. |
| Inventory Count | End-of-day stock record logged in `fr_f07_daily_inventory` (120 rows). |

## 2. Bespoke Metric Formulas

- **Weekly Net Sales** = SUM(`net_sales`) from `fr_f07_daily_sales`; cumulative 20-day revenue is $1,104.00 across 20 records (mean $55.20/day).
- **Network Royalty Base** = SUM(`royalty_sales_amount`) from `franchise_royalty_summary`; totals $188,220.00 across 36 rows (average ticket $5,228.33).
- **Daily Report Count** = COUNT(`report_id`) in `franchise_daily_sales_reports`; spans 240 network rows totaling $13,976.00 (mean $58.23).
- **Inventory on Hand** = SUM(`closing_units`) across 120 rows in `fr_f07_daily_inventory`.

## 3. Status and Category Encodings

| Stored value | Meaning | Included in settlement |
| --- | --- | --- |
| `ACTIVE` | Agreement effective 2026-01-15 across all 12 franchise agreements | Yes |
| `ZREL` | Zero-value redemption line tracked in POS audit logs | No |
| `SETTLED` | Processed register tenders cleared via processor batch | Yes |

## 4. Reporting Caveats

- `franchise_weekly_packs` and `royalty_statements` currently contain 0 rows centrally; queries must reference franchisee table `fr_f07_weekly_pack`.
- Daily sales data in `fr_f07_daily_sales` closes at 2026-08-20; records for 2026-08-21 remain unposted as of the 17:00:00 simulation timestamp.
- Franchisee `f07` labor records in `fr_f07_daily_labor` contain 20 rows matching the 20-day operational sales window.
- Inventory snapshots in `fr_f07_daily_inventory` (120 rows) track across distinct ingredient par profiles.