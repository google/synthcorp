# Franchisee f01 Weekly Pack & Settlement Reference

## Terminology

| Term | Definition |
| --- | --- |
| Weekly Pack | Summary envelope stored in `fr_f01_weekly_pack` (2 rows logged for prior weekly cycles). |
| Daily Sales Report | Day-level register record in `fr_f01_daily_sales` (13 rows, $778.00 gross revenue, 2026-08-01 to 2026-08-13). |
| Inventory Position | Store-level stock counts recorded in `fr_f01_daily_inventory` (78 rows logged). |
| Compliance Audit Row | Verification entries logged in `view_weekly_franchise_compliance_2026_08_14` (156 rows). |

## Bespoke Metric Formulas

- **Weekly Net Sales**: SUM(`net_sales`) from `fr_f01_daily_sales` across the 7-day reporting period ending 2026-08-14.
- **Royalty Base**: SUM(`gross_sales` - `exempt_sales`) from `fr_f01_daily_sales`; contractual rate drawn across the 12 `franchise_agreements`.
- **Receipt Count**: SUM(`receipt_count`) from `fr_f01_daily_sales` across all completed transactions.
- **Inventory On Hand**: SUM(`ending_quantity` * `unit_cost`) from `fr_f01_daily_inventory` across 78 tracked inventory items.
- **Settlement Net Due**: SUM(`royalty_fee` + `marketing_fee` - `settlement_credits`) using batch receipts reconciled against `card_settlements` ($2,458.14 total across 112 rows).

## Status Encodings

| Stored Value | Meaning | Counts Toward Settlement |
| --- | --- | --- |
| `SUBMITTED` | Daily register file received into `fr_f01_daily_sales`. | Yes |
| `VERIFIED` | Sales validated against register reconciliation sessions. | Yes |
| `PENDING_AUDIT` | Flagged for audit variance under compliance rules. | No |
| `CLOSED` | Finalized weekly pack record in `fr_f01_weekly_pack`. | Yes |

## Reporting Caveats

- `fr_f01_daily_sales` currently contains data for 2026-08-01 through 2026-08-13; sales for 2026-08-14 are unposted as of simulation timestamp 2026-08-14 17:00:00.
- Central table `franchise_weekly_packs` contains 0 rows; summary reporting must target the franchisee table `fr_f01_weekly_pack` (2 rows).
- Central tables `royalty_statements` and `marketing_fund_contributions` have 0 rows; reference `franchise_royalty_summary` (24 rows, $125,040.00 gross amount) for macro assessments.
- Labor hours from `fr_f01_daily_labor` (13 rows) and inventory valuations from `fr_f01_daily_inventory` cut off at 2026-08-13 prior to the 2026-08-14 18:00:00 settlement close.