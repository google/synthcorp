# Franchisee f03 Weekly Pack Summary Reference

## Terminology

| Term | Definition |
| --- | --- |
| Weekly Pack | Consolidated settlement and sales summary record stored in `fr_f03_weekly_pack` (2 rows). |
| Royalty Base | Net sales total qualifying for franchise royalty assessment from `fr_f03_daily_sales`. |
| Daily Sales Report | End-of-day register sales audit in `fr_f03_daily_sales` (13 rows, 2026-08-01 to 2026-08-13). |
| Inventory Position | Daily ingredient balance tracking logged in `fr_f03_daily_inventory` (78 rows). |

## Bespoke Metric Formulas and Thresholds

- **Weekly Net Sales**: SUM(`net_sales`) from `fr_f03_daily_sales`; totals $758.00 across 13 recorded dates (average $58.31 per daily report).
- **Franchise Royalty Base**: SUM(`gross_sales` - `tax_amount` - `discount_amount`) in `fr_f03_daily_sales`; feeds network `franchise_royalty_summary` (24 rows, $125,040.00 total, average $5,210.00).
- **Receipt Count**: SUM(`receipt_count`) from `fr_f03_daily_sales` across the 13 operating days for franchisee f03.
- **Inventory On Hand**: SUM(`quantity_on_hand` * `unit_cost`) from `fr_f03_daily_inventory` across all 78 daily ingredient snapshots.

## Status Code Encodings

| Stored Value | Meaning | Counts Toward Settlement |
| --- | --- | --- |
| `ACTIVE` | Agreement currently binding (`franchise_agreements`, 12 rows dated 2026-01-15). | Yes |
| `SUBMITTED` | Daily store sales batch received from register logs. | Yes |
| `POSTED` | Weekly pack totals approved and locked for settlement. | Yes |
| `PENDING` | Weekly pack record generated but awaiting settlement clearance. | No |

## Reporting Caveats

- Database state timestamp is 2026-08-14 17:00:00; events between 17:00:00 and the week close at 2026-08-14 18:00:00 are not reflected.
- The global table `franchise_weekly_packs` contains 0 rows; weekly packs are isolated in per-franchisee staging table `fr_f03_weekly_pack` (2 rows).
- `fr_f03_daily_sales` covers 2026-08-01 to 2026-08-13; final-day sales for 2026-08-14 are not yet closed into the table.
- Upstream tables `franchise_fee_schedules` and `royalty_statements` have 0 rows; calculations rely entirely on `fr_f03_daily_sales` and `franchise_agreements`.