# Consolidated Chain Sales Flash Reference (16:00 Cutoff)

Operational reference for the daily consolidated chain sales flash across company-operated stores and franchise locations as of 2026-08-16 16:00:00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Chain Net Sales | Consolidated net sales combining company store POS totals and in-hand franchise daily reports. |
| Cutoff Time | Exactly 16:00:00 simulation timestamp; determines inclusion in current day flash. |
| In-Hand Report | Franchise daily sales report submitted strictly prior to the 16:00:00 cutoff. |
| Late Report | Franchise daily report submitted at or after 16:00:00; excluded from current cycle. |

## 2. Bespoke Metric Formulas

- **Company Store Net Sales** = SUM(`gross_amount` - `discount_amount`) from register sessions where status is `ZREL`, aggregated across North, South, and Central regions (stores table count: 26).
- **Franchise Daily Net Sales** = SUM(`net_sales`) from `franchise_daily_sales_reports` submitted before 16:00:00 on the reporting date (`franchisees` count: 12).
- **Chain Flash Net Sales** = Company Store Net Sales (`ZREL`) + Franchise Daily Net Sales (submitted < 16:00:00).
- **Late Franchise Exclusion** = `net_sales` WHERE `submission_time` >= '16:00:00'; flagged for carryover to subsequent reporting cycle.

## 3. Status Encodings

| Stored value | Meaning | Included in 16:00 Flash |
| --- | --- | --- |
| `ZREL` | Company-store Z-report released and reconciled | Yes |
| `ON_TIME` | Franchise sales report submitted prior to 16:00 | Yes |
| `LATE` | Franchise report submitted at or past 16:00 cutoff | No |
| `PENDING` | Unsubmitted franchise daily sales report | No |

## 4. Reporting Caveats

- Aggregation covers exactly 3 regions (`regions` count: 3: North, South, Central) across 6 districts (`districts`: 6).
- `franchise_daily_sales_reports` contains 180 records ($10,484.00 total) spanning 2026-08-01 through 2026-08-15; any late submissions are held for the next cycle.
- Company store figures rely on released terminal registers (18 POS terminals across 26 stores).
- Reports submitted past 16:00:00 must never be manually backdated into the current flash subtotal.