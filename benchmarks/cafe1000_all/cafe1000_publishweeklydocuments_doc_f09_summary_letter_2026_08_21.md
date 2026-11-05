# Franchisee f09 Weekly Pack Summary Reference

Weekly pack operational metrics and rules for franchisee f09 for the cycle ending 2026-08-21 18:00:00.

## Terminology

| Term | Definition |
| --- | --- |
| Weekly Pack | Weekly franchisee reconciliation report stored in `fr_f09_weekly_pack` (3 rows). |
| Royalty Base | Net sales total used to assess monthly fees, tracked in `franchise_royalty_summary`. |
| Daily Sales Filing | Daily store revenue report filed under `fr_f09_daily_sales` (20 rows). |
| Inventory on Hand | Item-level stock counts logged in `fr_f09_daily_inventory` (120 rows). |

## Bespoke Metric Formulas and Thresholds

- **Weekly Net Sales** = SUM(`gross_amount` − `refund_amount`) from `fr_f09_daily_sales`; f09 accumulated $1,168.00 across 20 records (mean $58.40/day) through 2026-08-20.
- **Franchise Royalty Base** = SUM(`royalty_base_amount`) in `franchise_royalty_summary`; network volume stands at 36 records totaling $188,220.00 (mean $5,228.33).
- **Daily Inventory on Hand** = SUM(`quantity_on_hand`) from `fr_f09_daily_inventory`; tracks store stock levels across 120 entries.
- **Franchise Labor Hours** = SUM(`hours_worked`) from `fr_f09_daily_labor` spanning 20 daily reporting records.

## Status Code Encodings

| Stored value | Meaning | Counts toward settlement |
| --- | --- | --- |
| `ZREL` | Zero-variance release status validated during settlement reconciliation. | Yes |

## Reporting Caveats

- Database state cut-off is 2026-08-21 17:00:00; `fr_f09_daily_sales` ends on 2026-08-20 (20 daily records), so 2026-08-21 sales are unposted before the 18:00:00 pack generation.
- All 12 system agreements in `franchise_agreements` share a fixed commencement date of 2026-01-15.
- Network compliance monitor `view_weekly_franchise_compliance_2026_08_21` contains 240 records across all 12 franchisees (20 days per entity).
- Historical weekly pack summaries for franchisee f09 are limited to exactly 3 runs in `fr_f09_weekly_pack`.