# Head Office Consolidated Chain Sales Flash Reference

## Terminology

| Term | Definition |
| --- | --- |
| Chain Net Sales | Consolidated sales combining company-store ZREL register net sales and franchise net sales in hand before cutoff. |
| ZREL Subtotal | Net sales from company-operated store register sessions finalized under release code `ZREL`. |
| Flash Cutoff | Operational deadline at 16:00:00; franchise files received after this timestamp are deferred to the next cycle. |
| Operating Region | Geographic rollup tier covering North, South, and Central across the 3 configured regions. |

## Bespoke Metric Formulas

- **Company Store Net Sales** = SUM(`net_sales`) from register sessions where status is `ZREL` for the reporting date up to 16:00:00.
- **Franchise In-Hand Net Sales** = SUM(`net_sales`) from `franchise_daily_sales_reports` WHERE `submitted_at <= '2026-08-21 16:00:00'`.
- **Consolidated Chain Net Sales** = Company Store Net Sales + Franchise In-Hand Net Sales aggregated across North, South, and Central regions.
- **Late Franchise Exclusion Threshold** = Submissions with `submitted_at > '2026-08-21 16:00:00'` are flagged late, excluded from the day's flash, and carry into the next reporting cycle.

## Status Encodings

| Stored value | Meaning | Counts toward flash |
| --- | --- | --- |
| `ZREL` | Company-store register report finalized and released. | Yes |
| `IN_HAND` | Franchise report received prior to 16:00:00 cutoff. | Yes |
| `LATE` | Franchise report arriving past 16:00:00; excluded from current subtotal. | No |
| `PENDING` | Unsubmitted franchise daily sales report at 16:00:00 cutoff. | No |

## Reporting Caveats

- Franchise reports received past 16:00:00 are excluded from the current flash and accounted for in the subsequent reporting cycle.
- The 240 historical records in `franchise_daily_sales_reports` cover 2026-08-01 to 2026-08-20; flash generation on 2026-08-21 relies on in-hand intraday submissions across 12 franchisees.
- Company store subtotals roll up across 26 total stores distributed over North, South, and Central regions.
- Reporting view `view_daily_sales_flash_summary_2026_08_21` provides the base 8 company-store operational partitions for the 16:00:00 consolidation.