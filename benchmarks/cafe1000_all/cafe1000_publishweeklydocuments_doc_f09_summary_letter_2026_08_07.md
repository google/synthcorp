# Franchisee f09 Weekly Pack Summary Reference

Operational reference for franchisee `f09` weekly pack covering performance for week ending 2026-08-07 18:00:00 across 6 recorded sales dates (2026-08-01 to 2026-08-06).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Weekly Pack | Weekly consolidated report in `fr_f09_weekly_pack` aggregating daily sales, labor, and inventory logs. |
| Royalty Base | Net sales amount subject to contractual assessment from `franchise_agreements` executed 2026-01-15. |
| Daily Sales Report | Per-day store transmission row in `fr_f09_daily_sales` (6 records, total gross $336.00). |
| Inventory Balance | On-hand unit tracking snapshot recorded across 36 rows in `fr_f09_daily_inventory`. |

## 2. Metric Formulas and Thresholds

- **Weekly Net Sales** = SUM(`net_sales`) from `fr_f09_daily_sales`; equals $336.00 across 6 daily reports, averaging $56.00 per day.
- **Royalty Assessment** = `net_sales` × agreement royalty rate; system standard benchmark evaluates against network `franchise_royalty_summary` ($5,120.00 average across 12 franchisees).
- **Daily Labor Allocation** = SUM(`labor_hours`) across 6 rows in `fr_f09_daily_labor` evaluated against store schedule targets.
- **Inventory Stock Count** = Total unit count in `fr_f09_daily_inventory`; stock movements flagged if closing balance diverges from daily count logs.

## 3. Status Encodings

| Stored value | Meaning | Counts toward settlement |
| --- | --- | --- |
| `f09` | Assigned franchisee identifier for territory entity. | Yes |
| `2026-01-15` | Effective execution date for all 12 active `franchise_agreements`. | Yes |
| `America/Los_Angeles` | Store operating timezone across all 20 system retail locations. | Yes |

## 4. Reporting Caveats

- `fr_f09_daily_sales` contains exactly 6 daily rows (2026-08-01 through 2026-08-06); sales for 2026-08-07 close at 18:00:00 and are omitted prior to simulation cutoff 17:00:00.
- Central royalty statement tables (`royalty_statements`, `royalty_statement_lines`) contain 0 rows; calculations rely on `franchise_royalty_summary` and daily pack tables.
- Franchise agreements across all 12 operators lack automated fee records in `franchise_fee_schedules` (0 rows), requiring baseline agreement terms.
- System-level `franchise_weekly_packs` table has 0 rows; weekly auditing must query franchisee-specific partition `fr_f09_weekly_pack`.