# Franchisee f05 Weekly Pack Summary Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| Weekly Pack | Franchise weekly reporting archive stored in `fr_f05_weekly_pack` containing 3 summary rows. |
| Daily Sales Ledger | Store-level sales audit in `fr_f05_daily_sales` with 20 records totaling $1,124.00 (average $56.20). |
| Labor Log | Daily staffing time entries recorded in `fr_f05_daily_labor` spanning 20 records. |
| Daily Inventory | Item stock counts recorded in `fr_f05_daily_inventory` across 120 tracking records. |

## 2. Bespoke Metrics & Formulas

- **Net Sales**: SUM(`gross_amount`) in `fr_f05_daily_sales`; f05 totals $1,124.00 across 20 daily records from 2026-08-01 through 2026-08-20.
- **Royalty Base**: SUM(`gross_amount`) from `fr_f05_daily_sales` governed by `franchise_agreements` executed 2026-01-15, reconciling to `franchise_royalty_summary` ($188,220.00 across 36 network rows).
- **Average Ticket**: SUM(`gross_amount`) / COUNT(`receipt_id`) in `fr_f05_daily_sales`, tracking at $56.20 across 20 daily transaction summaries.
- **Card Settlement Share**: SUM(`amount`) in `card_settlements` (168 records, $3,984.28 gross across all stores) matching card settlement batches.

## 3. Reporting Caveats

- Operating records in `fr_f05_daily_sales`, `fr_f05_daily_labor`, and `fr_f05_daily_inventory` close at 2026-08-20; 2026-08-21 entries are unposted at simulation timestamp 2026-08-21 17:00:00.
- Global table `franchise_weekly_packs` contains 0 rows; weekly packs must be queried directly from `fr_f05_weekly_pack` (3 rows).
- Central tables `royalty_statements` and `royalty_statement_lines` contain 0 rows; royalty figures require referencing `franchise_royalty_summary` and `fr_f05_daily_sales`.
- Weekly network compliance validation relies on `view_weekly_franchise_compliance_2026_08_21` (240 rows across all 12 franchise operators).