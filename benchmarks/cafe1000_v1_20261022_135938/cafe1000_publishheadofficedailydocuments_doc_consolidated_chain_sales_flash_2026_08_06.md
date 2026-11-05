# Head Office Consolidated Chain Sales Flash Reference (2026-08-06 16:00:00)

## Terminology

| Term | Definition |
| --- | --- |
| Flash Cutoff | Daily 16:00:00 operational reporting deadline across all operating regions. |
| Company ZREL | Settled register reconciliation subtotal from `pos_z_reports` across 8 company stores. |
| Franchise Report | Daily net sales record submitted to `franchise_daily_sales_reports` by 12 franchisees. |
| Chain Net Sales | Combined total of regional company ZREL net sales and franchise sales in hand by 16:00. |

## Bespoke Metrics & Formulas

- **Regional Company Net Sales** = SUM(`pos_z_reports.net_sales`) aggregated across stores in `regions` (`North`, `South`, `Central`).
- **Eligible Franchise Net Sales** = SUM(`franchise_daily_sales_reports.net_sales`) WHERE `submitted_at` <= '2026-08-06 16:00:00'.
- **Chain Net Sales Flash** = Regional Company Net Sales + Eligible Franchise Net Sales.
- **Late Franchise Exclusion Threshold** = Franchise reports with `submitted_at` > '2026-08-06 16:00:00'; exclusion flag is binary (1/0).

## Status Encodings

| Stored Value | Meaning | Counts Toward Flash |
| --- | --- | --- |
| `ZREL` | Closed and released POS register session; standard company store subtotal. | Yes |
| `ON_TIME` | Franchise report received on or before 16:00:00 cutoff. | Yes |
| `LATE` | Franchise report received after 16:00:00 cutoff; held for next reporting cycle. | No |
| `MISSING` | Franchise report unsubmitted at flash cutoff; excluded from aggregate. | No |

## Reporting Caveats

- 12 franchisees (`fr_f01`–`fr_f12`) contribute to franchise daily sales; records submitted past 16:00:00 roll into the next cycle and must not be retroactively backfilled.
- Company store totals derive exclusively from the 8 operational company stores (`pos_s01`–`pos_s08`) across 3 `regions` and 6 `districts`.
- Exactly 60 historical franchise daily sales reports ($3,380.00 total) exist in `franchise_daily_sales_reports` prior to the 2026-08-06 flash cycle.
- Do not combine pending `register_sessions` (108 total) with `pos_z_reports` (85 total, $34,690.48 gross); only closed `ZREL` batches count.