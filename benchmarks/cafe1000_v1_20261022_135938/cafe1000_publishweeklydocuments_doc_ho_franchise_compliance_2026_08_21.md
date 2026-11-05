# Head Office Franchise Compliance Report - Week Ending 2026-08-21 18:00:00

## 1. Terminology

| Term | Definition |
| --- | --- |
| Daily Sales Report | Row in `franchise_daily_sales_reports` logging daily turnover and compliance status. |
| Compliance Week | Seven-day reporting cycle from `business_date` 2026-08-14 through 2026-08-20. |
| Submission Deadline | 07:00:00 local time on the day immediately following `business_date`. |

## 2. Bespoke Metric Formulas and Thresholds

- **Daily Compliance Rate** = COUNT(CASE WHEN `submission_status` = 'ON_TIME' THEN 1 END) ÷ COUNT(`submission_status`); target threshold is 1.00 (100%).
- **Lateness Threshold** = `received_at` > (`business_date` + INTERVAL '1 day' + TIME '07:00:00'); flags record as 'LATE'.

## 3. Submission Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `ON_TIME` | Received by 07:00:00 following `business_date` (74 week records). | Yes |
| `LATE` | Received after 07:00:00 deadline (10 week records). | No |

## 4. Late Submissions (Week Ending 2026-08-21)

- **Golden State Roasters** (`franchisee_id` 12, `store_code` 'f12'): 1 late report for `business_date` 2026-08-14 (received 2026-08-16 08:00:00).
- **Pioneer Valley Roasters** (`franchisee_id` 3, `store_code` 'f03'): 1 late report for `business_date` 2026-08-15 (received 2026-08-17 08:00:00).
- **Bay Area Coffee Ventures** (`franchisee_id` 10, `store_code` 'f10'): 2 late reports for `business_date` 2026-08-15 and 2026-08-19.
- **Valley Roast Partners** (`franchisee_id` 9, `store_code` 'f09'): 3 late reports for `business_date` 2026-08-16, 2026-08-18, and 2026-08-20.
- **Highland Espresso Corp** (`franchisee_id` 6, `store_code` 'f06'): 2 late reports for `business_date` 2026-08-17 and 2026-08-18.
- **Olympic Brews LLC** (`franchisee_id` 11, `store_code` 'f11'): 1 late report for `business_date` 2026-08-18 (received 2026-08-20 08:00:00).

## 5. Reporting Caveats

- The weekly cycle evaluates 84 records (7 days × 12 franchisees); 74 submissions were `ON_TIME` and 10 were `LATE`.
- Six franchisees achieved 100% on-time compliance: Summit Brews Group, Redwood Retail Operators, Cascade Coffee Partners, Evergreen Cafe Group, Metro Coffee Holdings, and Soundside Beverages.
- Valley Roast Partners submitted `business_date` 2026-08-20 on 2026-08-22 08:00:00, which posted after the week-ending snapshot cut-off.
- Historical `franchise_daily_sales_reports` table contains 240 records spanning 2026-08-01 through 2026-08-20 ($13,976.00 gross revenue).