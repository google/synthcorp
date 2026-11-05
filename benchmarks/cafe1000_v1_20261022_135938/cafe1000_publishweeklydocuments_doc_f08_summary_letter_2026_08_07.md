# Franchisee f08 Weekly Pack Reference — Week Ending 2026-08-07

## 1. Terminology

| Term | Definition |
| --- | --- |
| Weekly Pack | Rollup letter in `fr_f08_weekly_pack` (1 row) summarizing sales, labor, and inventory. |
| Royalty Base | Net sales submitted via `fr_f08_daily_sales` across 6 report records (2026-08-01 to 2026-08-06). |
| Inventory on Hand | Item tracking counts logged across 36 rows in `fr_f08_daily_inventory`. |
| Settlement Batch | POS register settlement closed via `pos_s08_z_reports` (12 records). |

## 2. Bespoke Metric Formulas and Thresholds

- **Weekly Net Sales** = SUM(`gross_sales`) from `fr_f08_daily_sales`; totals $340.00 across 6 records with average ticket $56.67.
- **POS Ticket Total** = SUM(`amount`) from `pos_s08_tickets`; registers 517 tickets totaling $4,602.94 (average $8.90).
- **Settlement Tender Volume** = SUM(`tender_amount`) from `pos_s08_tenders`; balances 497 records totaling $4,863.35.
- **Royalty Assessment Benchmark** = SUM(`royalty_due`) from `franchise_royalty_summary`; averages $5,120.00 per franchisee ($61,440.00 total across 12 franchisees).

## 3. Status Code and Category Encodings

| Stored value | Meaning | Counts toward settlement |
| --- | --- | --- |
| `f08` | Assigned franchisee identifier holding agreement executed 2026-01-15. | Yes |
| `s08` | Matched store register location logging 1,109 items in `pos_s08_ticket_items`. | Yes |
| `12` | Total franchised network store count mapped in `franchise_territories`. | Yes |

## 4. Reporting Caveats

- `fr_f08_daily_sales` covers 2026-08-01 through 2026-08-06; transactions for 2026-08-07 remain open until the 18:00:00 cutoff.
- Franchisee f08 accounts for $340.00 of the $4,096.00 aggregate recorded in `franchise_daily_sales_reports` (72 total records).
- All 12 `franchise_agreements` share the execution date 2026-01-15; no agreement renewals or amendments are posted.
- Network audit tracking in `view_weekly_franchise_compliance_2026_08_07` evaluates exactly 72 daily report rows.