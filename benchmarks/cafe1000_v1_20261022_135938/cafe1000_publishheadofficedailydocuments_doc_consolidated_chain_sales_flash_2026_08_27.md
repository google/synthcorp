# Head Office Consolidated Chain Sales Flash Reference (16:00 Cutoff)

## 1. Terminology

| Term | Definition |
| --- | --- |
| Chain Net Sales | Consolidated net sales combining company store `ZREL` subtotals and timely franchise daily reports. |
| 16:00 Cutoff | Strict operational deadline (2026-08-27 16:00:00); submissions past this timestamp are excluded. |
| Company Flash Subtotal | Aggregated `ZREL` net sales across 8 company-operated stores in North, South, and Central regions. |
| Timely Franchise Report | Record in `franchise_daily_sales_reports` submitted at or prior to the 16:00:00 deadline. |

## 2. Bespoke Metric Formulas and Thresholds

- **Company Store Net Sales** = `SUM(net_sales)` from `pos_z_reports` or `view_daily_sales_flash_summary_2026_08_27` WHERE `report_type = 'ZREL'`, grouped by `region_name` (North, South, Central).
- **Timely Franchise Net Sales** = `SUM(net_sales)` from `franchise_daily_sales_reports` WHERE `report_date = '2026-08-27'` AND `submitted_at <= '2026-08-27 16:00:00'`.
- **Consolidated Chain Net Sales** = Company Store Net Sales + Timely Franchise Net Sales.
- **Late Franchise Variance** = `SUM(net_sales)` from `franchise_daily_sales_reports` WHERE `submitted_at > '2026-08-27 16:00:00'`; flagged for deferral to the subsequent reporting cycle.

## 3. Status Code and Category Encodings

| Stored value | Meaning | Counts |
| --- | --- | --- |
| `ZREL` | Approved POS register Z-report for company stores. | Yes |
| `ON_TIME` | Franchise report submitted at or before 16:00:00. | Yes |
| `LATE` | Franchise report submitted after 16:00:00; deferred to next cycle. | No |
| `PENDING` | Missing submission from an active franchisee as of cutoff. | No |

## 4. Reporting Caveats

- `franchise_daily_sales_reports` tracks 312 historical rows through 2026-08-26; 2026-08-27 reports received after 16:00:00 must be excluded from today's flash.
- Company store summaries are derived from 8 operating stores (`view_daily_sales_flash_summary_2026_08_27` has 8 rows) across North, South, and Central regions.
- All 12 franchise entities (`dim_franchisee` has 12 rows) are evaluated against the cutoff; missing franchisee reports do not delay chain consolidation.
- Sales flagged as `LATE` are never retroactively added into the closed 16:00 flash; they roll into the subsequent reporting cycle.