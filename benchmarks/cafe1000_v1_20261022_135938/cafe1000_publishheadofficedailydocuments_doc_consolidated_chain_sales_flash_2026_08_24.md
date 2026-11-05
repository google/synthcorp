# Head Office Consolidated Chain Sales Flash Reference (2026-08-24 16:00:00)

## 1. Terminology

| Term | Definition |
| --- | --- |
| Chain Net Sales | Consolidated net revenue combining company-store ZREL sales and in-hand franchise daily net sales. |
| ZREL Subtotal | POS daily register summary marked zero-balanced and released for company-operated stores. |
| 16:00 Cutoff | Reporting deadline; submissions after 16:00:00 are flagged late and roll into the subsequent cycle. |
| Operating Region | The 3 company geographic divisions: North, South, and Central (spanning 6 districts and 26 stores). |

## 2. Metric Formulas

- **Company Store ZREL Net Sales** = SUM(`net_sales`) FROM `pos_z_reports` WHERE `status = 'ZREL'` AND `region_id` IN ('North', 'South', 'Central').
- **Franchise In-Hand Sales** = SUM(`net_sales`) FROM `franchise_daily_sales_reports` WHERE `submitted_at <= '2026-08-24 16:00:00'` AND `report_date = '2026-08-24'`.
- **Chain Net Sales Flash** = `Company Store ZREL Net Sales` + `Franchise In-Hand Sales`.
- **Late Submission Threshold** = Franchise reports where `submitted_at > '2026-08-24 16:00:00'`; flagged `status = 'LATE'` and excluded from that day's flash total.

## 3. Status Encodings

| Stored value | Meaning | Counts toward 16:00 Flash |
| --- | --- | --- |
| `ZREL` | Register session closed, balanced, and released for company stores. | Yes |
| `SUBMITTED` | Franchise daily net_sales report received prior to 16:00:00 cutoff. | Yes |
| `LATE` | Franchise report received after 16:00:00 cutoff; deferred to next cycle. | No |
| `OPEN` | Register session unclosed or pending audit; excluded from sales flash. | No |

## 4. Reporting Caveats

- As of 2026-08-24 16:00:00, historical `franchise_daily_sales_reports` contains 276 rows across 12 franchisees ($16,060.00 total) covering 2026-08-01 through 2026-08-23.
- Company-store flash aggregation relies on 8 stores reporting into `view_daily_sales_flash_summary_2026_08_24`.
- A franchise report timestamped past 16:00:00 cannot be manually forced into the day's flash; it must defer to the next reporting cycle.
- Company POS registers (24 active registers, 390 historical `pos_z_reports` rows totaling $199,544.52) only post to regional subtotals upon confirmed `ZREL` status.