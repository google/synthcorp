# Franchisee Weekly Pack Summary — Franchisee f09

Operational review for franchisee `f09` covering 13 daily reporting cycles (2026-08-01 through 2026-08-13) for week ending 2026-08-14 18:00:00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Weekly Pack | Weekly operational report and settlement summary recorded in `fr_f09_weekly_pack` (2 rows). |
| Royalty Base | Net reportable sales total calculated from `fr_f09_daily_sales` (13 rows, $798.00 gross revenue). |
| Daily Inventory | Physical count entries from `fr_f09_daily_inventory` across 78 logged snapshots. |
| Settlement Summary | Reconciled net franchisee payout vs royalties assessed across `fr_f09_weekly_pack`. |

## 2. Metrics and Formulas

- **Weekly Net Sales** = SUM(`gross_amount` - `discount_amount`) from `fr_f09_daily_sales`; totals $798.00 across 13 recorded daily files (average ticket $61.38).
- **Royalty Assessment** = SUM(`net_sales`) × royalty rate applied against `fr_f09_daily_sales` to generate franchise royalty receivables.
- **Inventory on Hand** = SUM(`closing_quantity`) in `fr_f09_daily_inventory`; 78 daily component snapshot records spanning 2026-08-01 to 2026-08-13.
- **Settlement Net Payout** = `net_sales` - `royalty_amount` - `tech_fee_amount` in `fr_f09_weekly_pack`.

## 3. Status Encodings

| Stored value | Meaning | Counts toward royalty |
| --- | --- | --- |
| `ACTIVE_L2` | Franchise agreement fully executed and operating across territory. | Yes |
| `ZREL` | Zero-revenue loyalty event or non-revenue scan in `pos_loyalty_scans_raw`. | No |
| `SETTLED` | Batch processed and closed in `card_settlements` (112 batches, $2,458.14). | Yes |
| `VOID` | Cancelled register item from `receipt_voids` (210 rows) or `pos_voids_raw` (183 rows). | No |

## 4. Reporting Caveats

- Operating records run through 2026-08-13; sales for 2026-08-14 cut off at simulation time 17:00:00 before the 18:00:00 weekly boundary.
- Global table `franchise_weekly_packs` contains 0 rows; weekly packs are maintained directly in partition `fr_f09_weekly_pack` (2 rows).
- Labor data in `fr_f09_daily_labor` covers 13 operational rows and must be joined on `sales_date` rather than shift punch IDs.
- Delivery platform adjustments (`dd_adjustments` total -$71.95; `ue_disputes` total -$66.00) settle centrally and are excluded from franchisee in-store net sales.