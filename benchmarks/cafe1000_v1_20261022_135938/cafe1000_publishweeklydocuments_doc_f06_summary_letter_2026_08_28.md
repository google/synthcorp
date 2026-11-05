# Franchisee f06 Weekly Pack Summary Reference

Weekly pack metrics and settlement reference for franchisee `f06` for the week ending 2026-08-28 18:00:00.

## Terminology

| Term | Definition |
| --- | --- |
| Weekly Pack | Aggregated 7-day operational reporting pack stored in `fr_f06_weekly_pack` (4 rows total across simulation). |
| Royalty Base | Net sales subject to franchise fee schedules, evaluated from `franchise_daily_sales_reports` / `fr_f06_daily_sales`. |
| Settlement Summary | Reconciled net franchisee payable combining card processor batches, delivery settlements, and royalty withholdings. |
| Inventory on Hand | Daily closing stock levels captured across the 6 tracked SKUs in `fr_f06_daily_inventory`. |

## Bespoke Metric Formulas & Thresholds

- **Weekly Net Sales**: SUM(`gross_sales` − `discounts`) from `fr_f06_daily_sales` across the 7-day reporting cycle ending 2026-08-28. Total simulation period across 27 records generated $1,538.00 gross revenue ($56.96 average ticket).
- **Royalty Base**: SUM(`net_sales`) from `fr_f06_daily_sales` where sales exclude sales tax and approved goodwill credits (`goodwill_credits`).
- **Weekly Receipt Count**: COUNT(`receipt_id`) from `receipts` filtered by store ownership assigned to `f06`; operational receipts across all entities average $11.75 per ticket.
- **Inventory Discrepancy Threshold**: Daily variance evaluated against `view_weekly_inventory_variance_2026_08_28`; variance exceeding ±3.0% of on-hand counts triggers audit escalation.

## Status Encodings

| Stored Value | Meaning | Counts toward Net Sales |
| --- | --- | --- |
| `ACTIVE_L2` | Fully verified sales record ready for royalty calculation | Yes |
| `ZREL` | Zero-price promotion / loyalty redemption line | No |
| `DRAFT` | Unaudited daily store upload; pending close-of-day register z-report | No |
| `SETTLED` | Batch closed and posted in `card_settlements` | Yes |

## Reporting Caveats

- `franchise_weekly_packs` table currently has 0 rows; analytics queries must read directly from franchisee-specific table `fr_f06_weekly_pack` (4 rows).
- Daily sales records in `fr_f06_daily_sales` run from 2026-08-01 through 2026-08-27; the partial operating hours for 2026-08-28 cut off at simulation time 17:00:00.
- `ext_royalty_statements_july` and `tmp_royalty_recalc_july` (12 rows each) reflect $0.00 base and must not be used for August 2026 calculations.
- Franchise compliance monitoring view `view_weekly_franchise_compliance_2026_08_28` holds 324 records covering 2026-08-01 through 2026-08-27.