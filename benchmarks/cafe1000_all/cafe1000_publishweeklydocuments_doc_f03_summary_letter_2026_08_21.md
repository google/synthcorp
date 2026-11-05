# Franchisee f03 Weekly Pack Summary Reference

Operational rules and data boundaries for franchisee `f03` covering weekly net sales, royalty base, receipt counts, inventory on hand, and settlement summary for the week ending 2026-08-21 18:00:00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Weekly Pack | Aggregated report compiled in `fr_f03_weekly_pack` (3 rows historical), validating weekly performance against compliance rules. |
| Daily Sales Flash | Daily store batch sales logged in `fr_f03_daily_sales` (20 rows, $1,188.00 total gross, average ticket $59.40). |
| Inventory on Hand | Daily stock and ingredient on-hand snapshot recorded in `fr_f03_daily_inventory` (120 rows). |
| Royalty Base | Net sales qualifying for franchise fee calculation under the agreement dated 2026-01-15. |

## 2. Metric Formulas and Thresholds

- **Weekly Net Sales** = SUM(`gross_amount`) - SUM(`tax_amount`) from `fr_f03_daily_sales` across the 7-day trailing period ending 2026-08-21.
- **Royalty Base** = SUM(`net_sales`) from qualifying sales reports; reconciles to `franchise_royalty_summary` (36 records, $188,220.00 gross total across all 12 franchisees).
- **Average Daily Receipt Amount** = SUM(`gross_sales`) ÷ COUNT(`records`) in `fr_f03_daily_sales`; historical baseline is $59.40 per report record.
- **Daily Inventory Tracking** = COUNT(`inventory_records`) in `fr_f03_daily_inventory` evaluates par levels against 120 logged counts across 20 operational days.

## 3. Status Encodings

| Stored Value | Meaning | Counts in Royalty Base |
| --- | --- | --- |
| `A` | Active franchise agreement under `franchise_agreements` (12 rows). | Yes |
| `COMPLIANT` | Met weekly reporting thresholds in `view_weekly_franchise_compliance_2026_08_21` (240 rows). | Yes |
| `PENDING_SETTLE` | Unsettled transactions prior to daily register close. | No |
| `RECONCILED` | Register session balanced via `register_reconciliations` (378 rows). | Yes |

## 4. Reporting Caveats

- Central table `franchise_weekly_packs` contains 0 rows; weekly packs are staged in `fr_f03_weekly_pack` (3 rows).
- Operational window for `fr_f03_daily_sales` spans 2026-08-01 through 2026-08-20; transactions for 2026-08-21 remain unclosed before the 18:00:00 cutoff.
- Franchise agreement terms apply uniformly from the 2026-01-15 execution date across all 12 franchise territories.
- Inventory audit variance relies on `view_weekly_inventory_variance_2026_08_21` (24 rows), not ad-hoc stock adjustments.