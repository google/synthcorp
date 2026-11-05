# Head Office Consolidated Chain Sales Flash (as of 2026-08-08 16:00:00)

Consolidated chain flash covers 20 stores (across North, South, Central regions), 12 franchisees, and 8 company stores reporting via registers.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Chain Net Sales | Combined total of company store ZREL sales and eligible franchise submissions. |
| ZREL Subtotal | Net register sales from company-operated stores derived from closed Z-reports (`pos_z_reports`). |
| 16:00 Cutoff | Deadline for franchise daily reports (`franchise_daily_sales_reports`) to enter the current flash. |
| Late Report | Any franchise sales submission received after 16:00:00; excluded from flash and deferred to next cycle. |

## 2. Bespoke Metric Formulas

- **Company Store Net Sales** = `SUM(total_amount)` from `pos_z_reports` filtered by `status_code = 'ZREL'`.
- **Franchise In-Hand Sales** = `SUM(net_sales)` from `franchise_daily_sales_reports` WHERE `submitted_at <= '2026-08-08 16:00:00'`.
- **Chain Flash Net Sales** = Company Store Net Sales + Franchise In-Hand Sales. Excludes franchise reports arriving past 16:00.
- **Franchise Compliance Rate** = Count of on-time franchisee reports divided by 12 active franchisees.

## 3. Status Code Encodings

| Stored value | Meaning | Counts toward flash |
| --- | --- | --- |
| `ZREL` | Z-Report Released / finalized company register batch. | Yes |
| `ON_TIME` | Franchise report submitted prior to 16:00:00 cutoff. | Yes |
| `LATE` | Franchise report submitted past 16:00:00 cutoff. Excluded until next cycle. | No |
| `PENDING` | Missing or unsubmitted franchise daily register pack. | No |

## 4. Reporting Caveats

- `franchise_daily_sales_reports` contains 84 rows spanning 2026-08-01 through 2026-08-07 totaling $4,828.00; any 2026-08-08 franchise report arriving after 16:00:00 is strictly deferred.
- Company stores span 3 regions (`regions` = 3: North, South, Central) and 6 districts (`districts` = 6); all 8 company store POS feeds (`pos_s01` through `pos_s08`) must register `ZREL` to compute the regional subtotal.
- Do not pull wholesale revenue ($22,200.00 across 74 `wholesale_invoices`) or web orders ($14,922.00 across 304 `web_orders`) into the retail store flash.