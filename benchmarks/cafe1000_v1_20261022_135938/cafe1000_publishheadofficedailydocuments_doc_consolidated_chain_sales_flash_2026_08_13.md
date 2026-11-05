# Head Office Consolidated Chain Sales Flash Reference (2026-08-13 16:00:00)

## Terminology

| Term | Definition |
| --- | --- |
| Flash Sales | Consolidated chain sales aggregated by 16:00:00 for executive reporting. |
| Company Subtotal | Regional sum of company-operated store net sales recorded under `ZREL`. |
| Franchise Net Sales | Daily sales submitted by the 12 franchisees (`fr_f01`–`fr_f12`). |
| Late Report | Franchise report submitted after 16:00:00; excluded from current flash. |

## Metric Formulas and Thresholds

- **Company Store Net Sales** = SUM(`net_sales`) WHERE `status_code = 'ZREL'`, grouped by `region_id` across North, South, and Central.
- **Franchise In-Hand Sales** = SUM(`net_sales`) FROM `franchise_daily_sales_reports` WHERE `submitted_at <= '2026-08-13 16:00:00'`.
- **Chain Net Sales** = Company Store Net Sales (`ZREL`) + Franchise In-Hand Sales.
- **Submission Cutoff Threshold** = Franchise submission timestamp `<= 16:00:00`. Submissions past cutoff roll into the subsequent reporting cycle.

## Status Encodings

| Stored Value | Meaning | Counts Toward Flash |
| --- | --- | --- |
| `ZREL` | Company-store transaction net subtotal released for flash aggregation. | Yes |
| `ON_TIME` | Franchise report received on or before 16:00:00 cutoff. | Yes |
| `LATE` | Franchise report received past 16:00:00; excluded from current subtotal. | No |

## Reporting Caveats

- Total estate consists of 20 stores: 8 company-operated units (`pos_s01`–`pos_s08`) and 12 franchise locations across 3 regions.
- Prior cycle `franchise_daily_sales_reports` tracks 144 rows totaling $8,340.00 across 12 franchisees from 2026-08-01 through 2026-08-12.
- Current-day company-store operational figures feed into 8 rows in `view_daily_sales_flash_summary_2026_08_13`.
- Any franchise report arriving past 16:00:00 is omitted from the flash subtotal and credited exclusively to the subsequent cycle.