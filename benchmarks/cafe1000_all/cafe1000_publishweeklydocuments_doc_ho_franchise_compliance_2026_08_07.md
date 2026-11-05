# Head Office Franchise Compliance Report - Week Ending 2026-08-07 18:00:00

## Terminology

| Term | Definition |
| --- | --- |
| Daily Sales Report | Single submission per franchisee store per `business_date` in `franchise_daily_sales_reports`. |
| Filing Deadline | 07:00:00 local time on the calendar day following the `business_date`. |
| Compliance Window | The 6-day reporting cycle covering `business_date` values 2026-08-01 through 2026-08-06. |

## Metrics and Thresholds

- **Timeliness Rate** = `COUNT(CASE WHEN submission_status = 'ON_TIME' THEN 1 END)` ÷ `COUNT(*)`, from `franchise_daily_sales_reports`. Compliance week achieved 86.11% (62 on-time filings out of 72 total).
- **Late Submission Count** = `COUNT(*)` WHERE `submission_status = 'LATE'`, reading `received_at` and `business_date`. Week total: 10 late reports.
- **Repeat Delinquency Flag** = Franchisees with ≥ 2 late daily filings within the weekly cycle (flags stores `f04`, `f06`, `f12`).

## Submission Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `ON_TIME` | Received by 07:00:00 on the following morning (62 records). | Yes |
| `LATE` | Received after 07:00:00 on the following morning (10 records). | No |

## Delinquent Franchisee Registry

| Franchisee ID | Store Code | Franchisee Name | Late Dates (2026) | Late Filings |
| --- | --- | --- | --- | --- |
| 2 | f02 | Summit Brews Group | 08-01 | 1 |
| 4 | f04 | Redwood Retail Operators | 08-01, 08-06 | 2 |
| 6 | f06 | Highland Espresso Corp | 08-03, 08-05 | 2 |
| 7 | f07 | Metro Coffee Holdings | 08-04 | 1 |
| 10 | f10 | Bay Area Coffee Ventures | 08-02 | 1 |
| 11 | f11 | Olympic Brews LLC | 08-03 | 1 |
| 12 | f12 | Golden State Roasters | 08-03, 08-05 | 2 |

## Reporting Caveats

- Store `f04` submitted its 2026-08-06 report on 2026-08-08 08:00:00, arriving past the 2026-08-07 18:00:00 report generation cutoff.
- Five franchisees achieved 100% on-time compliance with 0 late filings: `f01`, `f03`, `f05`, `f08`, and `f09` (6 submissions each).
- Table `franchise_weekly_packs` holds 0 rows; compliance metrics evaluate the 72 rows in `franchise_daily_sales_reports` directly.
- Total gross sales reported across all 72 daily franchise submissions equals $4,096.00 (averaging $56.89 per report).