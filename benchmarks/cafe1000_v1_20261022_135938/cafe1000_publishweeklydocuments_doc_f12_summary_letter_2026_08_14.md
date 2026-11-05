# Franchisee f12 Weekly Pack Summary — Week Ending 2026-08-14

Operational summary and settlement reference for franchisee `f12` covering the reporting window ending 2026-08-14 18:00:00 (simulation state 2026-08-14 17:00:00).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Weekly Pack | Aggregate report row in `fr_f12_weekly_pack` (2 stored cycles) synthesizing sales, inventory, and settlements. |
| Daily Sales Report | POS batch in `fr_f12_daily_sales` (13 rows, $798.00 total) covering 2026-08-01 through 2026-08-13. |
| Daily Inventory | Snapshot entry in `fr_f12_daily_inventory` (78 rows) tracking on-hand positions across store storage locations. |
| Royalty Base | Consolidated sales subject to franchise fees in `franchise_royalty_summary` (24 records company-wide, $125,040.00). |

## 2. Bespoke Metric Formulas and Thresholds

- **Weekly Net Sales** = SUM(`gross_revenue`) in `fr_f12_daily_sales` across the active weekly cycle; franchisee `f12` records $798.00 across 13 reporting dates (average $61.38/day).
- **Royalty Assessment** = Calculated against `royalty_base` from `franchise_royalty_summary` for franchisee agreements signed 2026-01-15; benchmark average is $5,210.00 per statement across 24 regional summaries.
- **Inventory On Hand Position** = COUNT(`inventory_id`) in `fr_f12_daily_inventory`; targets 6 balance snapshots per daily cycle across the 13 operating days (78 total rows).
- **Labor Shift Count** = SUM(`shift_records`) in `fr_f12_daily_labor` (13 rows total), tracking scheduled floor coverage.

## 3. Status Code and Category Encodings

| Stored value | Meaning | Counts in Settlement |
| --- | --- | --- |
| `f12` | Operating franchisee entity identifier (1 of 12 system franchisees). | Yes |
| `America/Los_Angeles` | Store operating timezone for register and daily sales settlement cutoff. | Yes |
| `view_weekly_franchise_compliance_2026_08_14` | Franchisee compliance review status batch (156 daily records evaluated). | Yes |

## 4. Reporting Caveats

- System operational logs reflect activity through 2026-08-13; sales for 2026-08-14 remain unclosed at simulation timestamp 17:00:00.
- Table `franchise_weekly_packs` holds 0 core records; lookups must query table `fr_f12_weekly_pack` (2 rows) directly.
- Table `franchise_fee_schedules` contains 0 rows; contract terms derive directly from `franchise_agreements` (12 rows).
- Delivery payouts (`dd_payouts` and `ue_settlements`) reconcile separately at 16:50:00 weekly and are excluded from register drawer counts.