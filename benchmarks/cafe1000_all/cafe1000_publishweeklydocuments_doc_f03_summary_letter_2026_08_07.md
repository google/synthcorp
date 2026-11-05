# Franchisee f03 Weekly Pack Reference — Week Ending 2026-08-07

Operational reference for franchisee f03 weekly consolidation covering sales, inventory, receipts, and royalty settlement through 2026-08-07 17:00:00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Weekly Pack | The single consolidation record stored in `fr_f03_weekly_pack`. |
| Daily Sales Report | Franchise daily transaction log row in `fr_f03_daily_sales`. |
| Daily Inventory Snap | Daily physical line entry in `fr_f03_daily_inventory`. |
| Royalty Base | Net sales baseline evaluated in `franchise_royalty_summary`. |

## 2. Bespoke Metric Formulas

- **Reported Net Sales** = SUM(`gross_amount`) across `fr_f03_daily_sales`; equals $344.00 across 6 recorded operating dates (2026-08-01 to 2026-08-06) with an average of $57.33 per day.
- **Franchise Agreement Standard Base** = `franchise_royalty_summary` benchmark of $5,120.00 per franchisee ($61,440.00 across all 12 franchise records).
- **Store Register Ticket Count** = COUNT(`ticket_id`) in `pos_s03_tickets`; totals 479 tickets with gross revenue of $4,451.96 (1,072 line items in `pos_s03_ticket_items` totaling $4,580.00).
- **Inventory Reporting Coverage** = COUNT(*) in `fr_f03_daily_inventory`; requires 36 rows (6 item entries daily across 6 logged operating dates).

## 3. Daily Operational Figures

| Feed Table | Record Count | Stored Amount / Volume | Earliest Date | Latest Date |
| --- | --- | --- | --- | --- |
| `fr_f03_daily_sales` | 6 | $344.00 | 2026-08-01 | 2026-08-06 |
| `fr_f03_daily_labor` | 6 | 6 shift records | 2026-08-01 | 2026-08-06 |
| `fr_f03_daily_inventory` | 36 | 36 stock positions | 2026-08-01 | 2026-08-06 |
| `fr_f03_weekly_pack` | 1 | 1 summary letter | 2026-08-07 | 2026-08-07 |

## 4. Reporting Caveats

- Operating records in `fr_f03_daily_sales` end on 2026-08-06; 2026-08-07 transactions had not posted prior to the 17:00:00 simulation cutoff.
- Central entity table `franchise_weekly_packs` contains 0 rows; summary letter reporting must read directly from the franchisee-specific partition `fr_f03_weekly_pack`.
- Tables `franchise_fee_schedules`, `royalty_statements`, and `royalty_statement_lines` contain 0 rows; query `franchise_royalty_summary` for settlement amounts.
- `pos_s03_z_reports` contains 12 reconciliation rows covering 2026-08-01 through 2026-08-06, matching 458 settled tenders in `pos_s03_tenders` ($4,731.35).