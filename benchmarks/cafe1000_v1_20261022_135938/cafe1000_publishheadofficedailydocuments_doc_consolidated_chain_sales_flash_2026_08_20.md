# Head Office Consolidated Chain Sales Flash Reference

Consolidated flash across 26 stores (including 12 franchise agreements across 12 franchisees) and 3 regions (North, South, Central) as of 2026-08-20 16:00:00.

## Terminology

| Term | Definition |
| --- | --- |
| Chain Net Sales | Aggregated company-operated store ZREL net sales plus eligible franchisee net sales submitted before cutoff. |
| ZREL Subtotal | Net sales generated from closed POS register sessions and certified Z-reports. |
| 16:00 Cutoff | Daily submission deadline (2026-08-20 16:00:00) determining same-day flash eligibility. |
| Late Report | Franchise daily report arriving strictly past 16:00:00; held for next reporting cycle. |

## Bespoke Metric Formulas

- **Company Store Net Sales** = `SUM(receipt_lines.line_total)` WHERE store is company-operated and POS session status is `ZREL`.
- **Franchise Net Sales Subtotal** = `SUM(franchise_daily_sales_reports.net_sales)` WHERE `submission_timestamp <= '2026-08-20 16:00:00'`.
- **Consolidated Chain Net Sales** = Company Store Net Sales + Franchise Net Sales Subtotal (reports in hand by 16:00).
- **Franchise Average Ticket** = `franchise_daily_sales_reports.gross_revenue` ÷ `franchise_daily_sales_reports.transaction_count`; baseline runs at $58.25 across 228 reports ($13,280.00 total).

## Status Encodings

| Stored value | Meaning | Included in 16:00 Flash |
| --- | --- | --- |
| `ZREL` | Company POS register session reconciled and released | Yes |
| `ON_TIME` | Franchise daily sales report submitted at or before 16:00 cutoff | Yes |
| `LATE` | Franchise report submitted past 16:00:00 cutoff | No |
| `PENDING` | Unsubmitted franchise daily pack or unclosed register drawer | No |

## Reporting Caveats

- Franchise reports submitted past 16:00:00 are strictly excluded from the current day flash and post to the subsequent cycle.
- Only the 3 configured regions (North, South, Central) and 6 districts roll up into consolidated chain reporting.
- Historical `franchise_daily_sales_reports` span 2026-08-01 through 2026-08-19; flash pulls same-day transmissions only.
- Unreconciled open register sessions without `ZREL` certification do not contribute to company-store subtotals.