# Franchisee f04 Weekly Pack Reference

Operational summary for franchisee `f04` covering daily sales, royalty calculations, and inventory across the 13 operating days (2026-08-01 to 2026-08-13) for the week ending 2026-08-14 18:00:00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Franchisee Pack | Weekly rollup bundle in `fr_f04_weekly_pack` (2 stored records) summarizing store performance. |
| Royalty Base | Net sales derived from `fr_f04_daily_sales` subject to contractual fee schedules. |
| Inventory Snapshot | Daily tracking record in `fr_f04_daily_inventory` (78 records across 13 days). |
| Daily Labor Log | Daily shift accounting in `fr_f04_daily_labor` (13 logged operational days). |

## 2. Metric Formulas and Thresholds

- **Daily Gross Sales** = SUM(`fr_f04_daily_sales.gross_amount`); totals $770.00 over 13 records with an average ticket of $59.23.
- **Weekly Royalty Base** = SUM(`franchise_daily_sales_reports.net_sales`) filtered to `franchisee_id = 'f04'`.
- **Receipt Count** = COUNT(`receipt_id`) from POS tickets; daily sales reports average 13 entries per franchisee across 156 total network records.
- **Inventory Variance** = SUM(`ending_stock` - `beginning_stock` - `received_qty` + `waste_qty`) from `fr_f04_daily_inventory`.

## 3. Status and Compliance Encodings

| Stored value | Meaning | Counts toward settlement |
| --- | --- | --- |
| `COMPLIANT` | Daily sales, labor, and inventory logs submitted within window. | Yes |
| `PENDING_SETTLEMENT` | Sales validated; awaiting bank transaction clearance post-2026-08-14. | Yes |
| `VARIANCE_FLAG` | Stock audit delta logged in `fr_f04_daily_inventory`. | No |

## 4. Reporting Caveats

- System simulation timestamp is 2026-08-14 17:00:00; activity between 17:00:00 and the 18:00:00 cutoff contains no posted `fr_f04_daily_sales` rows.
- `fr_f04_daily_sales` contains exactly 13 day records from 2026-08-01 through 2026-08-13; sales for 2026-08-14 are unfinalized.
- Central table `franchise_weekly_packs` holds 0 records; all franchisee summaries reside in bespoke table `fr_f04_weekly_pack`.
- Franchise agreements across all 12 operators share an effective start date of 2026-01-15.