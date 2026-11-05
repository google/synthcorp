# Head Office Consolidated Chain Sales Flash Reference

Operational snapshot as of 2026-08-17 16:00:00 covering 26 stores across 3 regions (North, South, Central), 12 franchisees, and 192 franchise daily sales reports.

## Terminology

| Term | Definition |
| --- | --- |
| Chain Net Sales | Combined total of company-store ZREL net sales and on-time franchise daily net sales. |
| Cutoff Time | Exactly 16:00:00 simulation time; delimits reports included in the current day's flash. |
| Flash Subtotal | Aggregated regional net sales compiled for North, South, and Central regions at cutoff. |
| Late Report | Any franchise report submitted after 16:00:00; excluded from flash and deferred to next cycle. |

## Bespoke Metric Formulas & Thresholds

- **Company Store Net Sales** = SUM(`pos_z_reports.net_sales`) aggregated by `regions.region_name` (North, South, Central) for company-operated units.
- **Franchise Flash Net Sales** = SUM(`franchise_daily_sales_reports.net_sales`) WHERE submission timestamp $\le$ '2026-08-17 16:00:00'.
- **Late Franchise Sales Carryover** = SUM(`franchise_daily_sales_reports.net_sales`) WHERE submission timestamp > '2026-08-17 16:00:00'; bucketed into subsequent cycle.
- **Consolidated Chain Net Sales** = Company Store Net Sales + Franchise Flash Net Sales.

## Status Encodings

| Stored value | Meaning | Included in Flash |
| --- | --- | --- |
| `ZREL` | POS Z-report released and balanced for company store day close. | Yes |
| `ON_TIME` | Franchise daily report submitted on or prior to 16:00:00 cutoff. | Yes |
| `LATE` | Franchise report arriving past 16:00:00 cutoff; held for next cycle. | No |
| `PENDING` | Missing or unsubmitted franchise store report for reporting cycle. | No |

## Reporting Caveats

- `franchise_daily_sales_reports` contains 192 rows totalling $11,176.00 (avg $58.21) across 12 franchisees spanning 2026-08-01 through 2026-08-16; submissions arriving after 16:00:00 on 2026-08-17 are strictly excluded.
- Company store POS extractions rely on 270 rows in `pos_z_reports` ($127,559.43 gross tender value) across 8 company store POS feeds (`pos_s01` through `pos_s08`).
- Reports arriving after the 16:00:00 cutoff are never restated retroactively in the current flash; they roll into the subsequent reporting cycle.