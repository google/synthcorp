# Franchisee f09 Weekly Pack Summary Reference

Operational reference for franchisee f09 weekly settlement pack, covering daily sales, royalty calculations, inventory positions, and ledger close through week ending 2026-08-28 18:00:00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Weekly Pack | 7-day operational rollup in `fr_f09_weekly_pack` (4 weekly packs generated across the 28-day cycle). |
| Daily Sales Report | Franchisee daily intake row in `fr_f09_daily_sales` (27 rows recorded, 2026-08-01 through 2026-08-27). |
| Daily Inventory Snap | Ingredient and item balances logged in `fr_f09_daily_inventory` (162 total rows, 6 items tracked daily). |
| Royalty Base | Net reportable sales volume sourced from `fr_f09_daily_sales` prior to fee calculation. |

## 2. Bespoke Metrics & Thresholds

- **Weekly Net Sales** = SUM(`net_sales`) from `fr_f09_daily_sales`; franchisee f09 cumulative sales stand at $1,594.00 across 27 operational days (average $59.04 per day).
- **Royalty Assessment Base** = SUM(`gross_amount`) in `franchise_royalty_summary`; system-wide network pool totals $248,880.00 across 48 franchisee statement periods (mean $5,185.00).
- **Daily Receipt Count** = COUNT(`receipt_id`) mapped via `franchise_daily_sales_reports` (324 network records, $18,732.00 total volume).
- **Inventory Variance Flag** = Difference between physical count and theoretical balance evaluated in `view_weekly_inventory_variance_2026_08_28` (32 tracked variance records across all units).

## 3. Status Encodings

| Stored value | Meaning | Included in Weekly Pack |
| --- | --- | --- |
| `ACTIVE_L2` | Active franchise territory compliance under `franchise_agreements` | Yes |
| `ZREL` | Relevant for royalty billing and settlement export | Yes |
| `POSTED` | Daily store sales journal finalized in `fr_f09_daily_sales` | Yes |
| `HOLD` | Disputed inventory variance or uncertified register reconciliation | No |

## 4. Reporting Caveats

- Daily sales for 2026-08-28 are cut off at simulation time 17:00:00; final Friday evening receipts settle into the subsequent weekly pack.
- `royalty_statements` holds 12 records at $0.00 pending end-of-month royalty sweep execution.
- Daily sales tables contain 27 reporting days (2026-08-01 to 2026-08-27), with week 4 closing on partial-day metrics.
- Multi-store compliance rollup in `view_weekly_franchise_compliance_2026_08_28` tracks 324 franchisee records.