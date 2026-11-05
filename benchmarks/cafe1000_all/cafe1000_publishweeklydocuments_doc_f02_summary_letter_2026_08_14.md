# Franchisee f02 Weekly Pack Reference Note

## Terminology

| Term | Definition |
| --- | --- |
| Weekly Pack | Consolidated weekly performance file stored in `fr_f02_weekly_pack` (2 rows recorded). |
| Daily Sales Submission | Daily store report in `fr_f02_daily_sales` (13 rows, $750.00 gross sales). |
| Daily Inventory Count | SKU balance snapshot stored in `fr_f02_daily_inventory` (78 rows logged). |
| Royalty Base | Net sales qualifying for royalty billing under `franchise_agreements` dated 2026-01-15. |

## Metric Formulas

- **Weekly Net Sales** = SUM(`gross_sales`) from `fr_f02_daily_sales`; equals $750.00 across 13 daily reports (averaging $57.69 per report).
- **Network Royalty Base** = SUM(`royalty_base`) from `franchise_royalty_summary`; totals $125,040.00 across 24 summary records (mean ticket $5,210.00).
- **Daily Inventory On Hand** = COUNT(`inventory_record_id`) in `fr_f02_daily_inventory`; evaluates to exactly 78 records through 2026-08-13.
- **Card Settlement Total** = SUM(`settlement_amount`) from `fct_card_settlements`; totals $1,173.82 across 48 processed records (mean ticket $24.45).

## Status Encodings

| Stored value | Meaning | Counts |
| --- | --- | --- |
| `ACTIVE` | Agreement executed 2026-01-15 across all 12 entries in `franchise_agreements`. | Yes |
| `COMPLIANT` | Verified submission in `view_weekly_franchise_compliance_2026_08_14` (156 total records). | Yes |
| `PENDING_SETTLEMENT` | Card transaction awaiting batch deposit across unprocessed processor sessions. | No |

## Reporting Caveats

- Operating records in `fr_f02_daily_sales` and `fr_f02_daily_labor` span 2026-08-01 through 2026-08-13 (13 records each); 2026-08-14 data is incomplete at simulation timestamp 17:00:00.
- The global table `franchise_weekly_packs` has 0 rows; weekly packs must be queried from the franchisee partition `fr_f02_weekly_pack` (2 rows).
- Total systemwide franchise sales in `franchise_daily_sales_reports` record 156 rows totaling $9,068.00 across all 12 franchisees.
- Card processing settlement transactions across the company account for 112 batch rows totaling $2,458.14 in `card_settlements`.