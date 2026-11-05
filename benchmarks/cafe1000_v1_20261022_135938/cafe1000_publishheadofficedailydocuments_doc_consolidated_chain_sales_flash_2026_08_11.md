# Consolidated Chain Sales Flash Reference (16:00 Cutoff)

## Terminology

| Term | Definition |
| --- | --- |
| Chain Net Sales | Combined company store ZREL net sales and franchise net sales submitted by 16:00:00. |
| Flash Cutoff | Hard operational deadline at 16:00:00 daily; submissions arriving after 16:00:00 are deferred. |
| Franchise Daily Report | Store-level daily net sales row from `franchise_daily_sales_reports` (120 rows across 12 franchisees). |
| Regional Subtotal | Aggregated sales across North, South, and Central regions (`dim_region`) for qualifying units. |

## Bespoke Metric Formulas

- **Chain Net Sales Flash** = SUM company store ZREL net sales + SUM(`franchise_daily_sales_reports.net_sales` WHERE `submission_time <= '16:00:00'`).
- **Regional Net Sales Subtotal** = SUM company ZREL sales + SUM eligible franchise `net_sales`, grouped by `dim_region.region_name` (North, South, Central).
- **Franchise Cutoff Compliance** = COUNT(`franchise_daily_sales_reports`) with `submission_time <= '16:00:00'` ÷ 12 expected franchise reports.

## Status Encodings

| Stored value | Meaning | Included in 16:00 Flash |
| --- | --- | --- |
| `ZREL` | Company-store sales release net sales status. | Yes |
| `ON_TIME` | Franchise daily report submitted $\le$ 16:00:00 on the report date. | Yes |
| `LATE` | Franchise daily report submitted > 16:00:00; deferred to next cycle. | No |

## Reporting Caveats

- Franchise reports submitted past 16:00:00 are flagged as late, excluded from the 2026-08-11 flash subtotal, and accounted for in the next reporting cycle.
- Chain estate consists of 20 stores: 8 company-operated stores across North, South, and Central regions, and 12 franchisee agreements (`franchisees`).
- Company store reporting for 2026-08-11 16:00:00 reconciles against 8 store rows in `view_daily_sales_flash_summary_2026_08_11` (covering units `pos_s01` through `pos_s08`).
- Historical `franchise_daily_sales_reports` account for 120 transactions ($6,996.00 gross revenue) spanning 2026-08-01 through 2026-08-10.