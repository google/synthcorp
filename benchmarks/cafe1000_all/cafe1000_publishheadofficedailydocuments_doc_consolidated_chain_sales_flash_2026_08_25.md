# Consolidated Chain Sales Flash Reference — 2026-08-25 16:00:00

Operational baseline: 26 stores across 6 districts and 3 regions (North, South, Central), with 12 franchisees and 288 franchise daily sales reports ($16,708.00 cumulative).

## Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Released net sales subtotal extracted from reconciled company store POS Z-reports. |
| Flash Subtotal | Aggregated intraday net sales assembled at the daily 16:00 cutoff. |
| Cutoff Time | Strict deadline (16:00:00) for including incoming franchisee reports in the current day's flash. |
| Subsequent Cycle | The following business day's reporting period where late franchise submissions are posted. |

## Metric Formulas and Thresholds

- **Company Regional Net Sales** = SUM(`net_sales`) from `pos_z_reports` filtered by `status = 'ZREL'`, grouped by `region_id` across North, South, and Central.
- **Franchise Flash Net Sales** = SUM(`net_sales`) from `franchise_daily_sales_reports` WHERE `submitted_at <= '2026-08-25 16:00:00'`.
- **Chain Consolidated Net Sales** = Company Regional Net Sales + Franchise Flash Net Sales.
- **Late Submission Threshold** = Franchise reports where `submitted_at > '16:00:00'` are flagged `LATE` and omitted from that day's flash sum.

## Status Encodings

| Stored Value | Meaning | Counts in 16:00 Flash |
| --- | --- | --- |
| `ZREL` | Company POS register reading finalized and released. | Yes |
| `ON_TIME` | Franchise daily net sales submitted at or prior to 16:00:00. | Yes |
| `LATE` | Franchise report submitted after 16:00:00 cutoff; held for next run. | No |
| `PENDING` | Awaiting franchise report submission; omitted from calculation. | No |

## Reporting Caveats

- Franchise reports marked `LATE` must never be back-aggregated into the historical 16:00 flash table; post them solely to the subsequent cycle.
- Company store totals require valid register closures across all 24 registers and 450 reconciliation records.
- Regional breakdown is strictly restricted to North, South, and Central; out-of-region or unassigned territory IDs must be rejected.
- As of 2026-08-25 16:00:00, `franchise_daily_sales_reports` contains 288 historical entries through 2026-08-24; missing same-day reports remain `PENDING`.