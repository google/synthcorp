# Franchisee f01 Weekly Pack Summary Reference

Operational reference for franchisee `f01` weekly pack generation for the period ending 2026-08-21 18:00:00 (simulation state 2026-08-21 17:00:00).

## Terminology

| Term | Definition |
| --- | --- |
| Weekly Pack | Compiled weekly summary in `fr_f01_weekly_pack` (3 rows). |
| Daily Sales Report | Source store report in `fr_f01_daily_sales` (20 rows, 2026-08-01 to 2026-08-20). |
| Daily Inventory Position | End-of-day stock record in `fr_f01_daily_inventory` (120 rows). |
| Royalty Summary | Multi-unit roll-up in `franchise_royalty_summary` (36 rows network-wide). |

## Bespoke Metrics

- **Weekly Net Sales**: SUM(`gross_amount`) minus allowances from `fr_f01_daily_sales`; cumulative gross across all 20 operational rows is $1,192.00 (mean $59.60/day).
- **Royalty Base**: SUM(`royalty_base_amount`) from `fr_f01_daily_sales` matching network reporting in `franchise_daily_sales_reports` (240 total rows, $13,976.00 gross).
- **Receipt Count**: COUNT(`receipt_id`) from `receipts` (16,112 transactions, $178,032.88 gross); excludes returns captured in `refunds` (40 transactions, $264.00 gross).
- **Inventory on Hand**: SUM(`quantity_on_hand`) from `fr_f01_daily_inventory` (120 rows) reconciled against par schedules in `par_levels` (320 rows).
- **Card Settlement Total**: SUM(`settlement_amount`) from `card_settlements` (168 batch rows, $3,984.28 gross across stores).

## Status Encodings

| Stored value | Meaning | Included in settlement pack |
| --- | --- | --- |
| `SUBMITTED` | Daily ledger transmitted from register; verified in `fr_f01_daily_sales`. | Yes |
| `RECONCILED` | POS record matched to register session and bank statement lines. | Yes |
| `ZREL` | Zero-balance loyalty reward or promotional clearance transaction. | No |
| `VOID` | Voided transaction logged in `receipt_voids` (316 rows). | No |

## Reporting Caveats

- `fr_f01_daily_sales` covers records from 2026-08-01 through 2026-08-20; transactions for 2026-08-21 post-17:00:00 remain unclosed at report cut-off.
- The central `franchise_weekly_packs` table has 0 rows; pack aggregations must read franchisee-specific table `fr_f01_weekly_pack`.
- `franchise_fee_schedules` and `royalty_statements` contain 0 rows; fee rules default to `franchise_royalty_summary` ($188,220.00 base).
- Store credit settlements exclude unbatched manual counts logged in `cash_drawer_counts` (378 rows).