# Franchisee f10 Weekly Pack Summary — Week Ending 2026-08-14

Operational reference for franchisee `f10` weekly settlement, sales reporting, and inventory audit through 2026-08-14 18:00:00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Daily Sales Report | One record in `fr_f10_daily_sales`; tracks daily store gross and settled receipts. |
| Weekly Pack | Weekly compliance summary in `fr_f10_weekly_pack` aggregating net sales, royalty, and labor. |
| Inventory Position | SKU stock balance recorded across 78 rows in `fr_f10_daily_inventory`. |
| Royalty Base | Net sales qualifying for royalty fee calculations under franchise agreements. |

## 2. Bespoke Metric Formulas and Thresholds

- **Weekly Net Sales** = SUM(`net_amount`) in `fr_f10_daily_sales`; total accumulated across 13 reporting dates (2026-08-01 to 2026-08-13) is $714.00 (average $54.92 per day).
- **Royalty Base** = SUM(`gross_amount` − `tax_amount`) from `franchise_daily_sales_reports` subject to agreement terms signed 2026-01-15.
- **Inventory on Hand Balance** = SUM(`closing_units`) across 78 records in `fr_f10_daily_inventory`.
- **Settlement Variance Threshold** = ABS(`reported_sales` − `settled_amount`) > $0.00 triggers audit escalation; system-wide baseline tracked in `view_weekly_franchise_compliance_2026_08_14` (156 rows).

## 3. Status Encodings

| Stored value | Meaning | Counts toward settlement |
| --- | --- | --- |
| `ACTIVE_L2` | Fully operational franchise territory agreement across 12 franchisees. | Yes |
| `ZREL` | Reconciled sales transaction released for royalty calculation. | Yes |
| `AUDIT_HOLD` | Daily batch flagged for inventory or cash discrepancy. | No |

## 4. Reporting Caveats

- `fr_f10_daily_sales` covers 13 operational days (2026-08-01 through 2026-08-13); records for 2026-08-14 are unclosed at simulation timestamp 17:00:00.
- Central `franchise_weekly_packs` table has 0 rows; franchisee reporting must read partition `fr_f10_weekly_pack` (2 rows).
- Central royalty statements (`royalty_statements` and `royalty_statement_lines`) have 0 rows; use `franchise_royalty_summary` (24 rows, $125,040.00 total) for historical baselines.
- Inventory audit variance must cross-reference `view_weekly_inventory_variance_2026_08_14` (16 rows) against local snapshots.