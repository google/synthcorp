# Head Office Consolidated Chain Sales Flash Reference

## Terminology

| Term | Definition |
| --- | --- |
| ZREL | Company-store register reconciliation record released for consolidation. |
| Chain Net Sales | Consolidated net sales combining company-store ZREL totals and eligible franchise reports. |
| 16:00 Cutoff | Strict operational deadline (16:00:00) for franchise daily sales ingestion into that day's flash. |
| Subsequent Cycle | Following reporting window where franchise submissions stamped after 16:00:00 are accounted for. |

## Metric Formulas and Thresholds

- **Company Region Net Sales** = SUM(`net_amount`) from POS Z-reports with status `'ZREL'`, aggregated across North, South, and Central regions across 6 districts.
- **Franchise Flash Net Sales** = SUM(`net_sales`) from `franchise_daily_sales_reports` where `submission_time` <= `'16:00:00'` for the target reporting date.
- **Consolidated Chain Net Sales** = Company Region Net Sales + Franchise Flash Net Sales.
- **Late Franchise Exclusion Threshold** = Franchise reports received with `submission_time` > `'16:00:00'` are flagged late, excluded from the flash subtotal, and deferred.

## Status Encodings and Regional Classifications

| Stored Value | Category / Meaning | Counts in Flash |
| --- | --- | --- |
| `ZREL` | Company-store reconciliation released for consolidation | Yes |
| `North` | Operating region (1 of 3 regions across 6 districts) | Yes |
| `South` | Operating region (1 of 3 regions across 6 districts) | Yes |
| `Central` | Operating region (1 of 3 regions across 6 districts) | Yes |
| `LATE` | Franchise submission past 16:00:00 cutoff | No |

## Reporting Caveats

- As of simulation snapshot 2026-08-05 16:00:00, the network comprises 20 stores (8 company-operated stores with 18 registers, and 12 franchisee operators).
- Ground-truth `franchise_daily_sales_reports` contains 48 rows spanning 2026-08-01 through 2026-08-04 totaling $2,704.00 (average $56.33 per report).
- Unsubmitted or late 2026-08-05 franchise daily reports arriving past 16:00:00 cannot be backfilled into the 16:00 flash and must post to the next reporting cycle.
- Company store sales subtotals aggregate only store reconciliations matching status `ZREL`.