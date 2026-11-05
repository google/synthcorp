# Franchisee f03 Weekly Pack Summary Reference

Operational reference for franchisee `f03` covering daily sales, royalty calculations, inventory positions, and weekly packs through week ending 2026-08-28 18:00:00.

## Terminology

| Term | Definition |
| --- | --- |
| Weekly Pack | Summary partition record stored in `fr_f03_weekly_pack` (4 rows MTD). |
| Royalty Base | Daily reportable gross sales logged in `fr_f03_daily_sales` (27 rows, $1,614.00 total). |
| Daily Inventory | Snapshot positions tracked in `fr_f03_daily_inventory` (162 rows MTD). |
| Network Compliance | Systemwide validation view `view_weekly_franchise_compliance_2026_08_28` (324 rows). |

## Bespoke Metric Formulas and Thresholds

- **Weekly Net Sales** = SUM(`gross_amount`) from `fr_f03_daily_sales`; cumulative MTD reaches $1,614.00 across 27 records (mean $59.78/day).
- **Network Royalty Benchmark** = Total volume in `franchise_royalty_summary` ($248,880.00 across 48 records, average $5,185.00 per pack).
- **Inventory On Hand** = COUNT(`inventory_item_id`) in `fr_f03_daily_inventory`; yields exactly 162 records (6 items tracked daily over 27 days).
- **Franchise Agreement Term** = Inception date fixed to `2026-01-15` across all 12 agreements in `franchise_agreements`.

## Status Code Encodings

| Stored Value | Meaning | Counts Toward Settlement |
| --- | --- | --- |
| `ACTIVE` | Executed contract in `franchise_agreements` (12 rows). | Yes |
| `ZREL` | Zero-balance released member record in daily audit views. | No |
| `PENDING` | Open settlement statement in `royalty_statements` (12 rows, $0.00). | No |

## Reporting Caveats

- `fr_f03_daily_sales` covers 2026-08-01 through 2026-08-27; sales for 2026-08-28 are not finalized prior to simulation cutoff 17:00:00.
- Central table `franchise_weekly_packs` holds 0 rows; all weekly packs are isolated in entity-specific partitions (`fr_f03_weekly_pack`).
- Base table `royalty_statements` shows $0.00 gross revenue pending reconciliation in `tmp_royalty_recalc_july` (12 rows).
- Full franchise compliance history across all 12 network franchisees totals 324 records in `franchise_daily_sales_reports`.