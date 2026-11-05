# Head Office Franchise Compliance Report - Week Ending 2026-08-14 18:00:00

## 1. Terminology

| Term | Definition |
| --- | --- |
| Daily Sales Report | Submission recorded per franchisee (`store_code`) for each operational `business_date`. |
| Submission Status | Head office compliance designation based on `received_at` timestamp vs. reporting deadline. |
| Compliance Window | The 7-day reporting cycle covering business dates 2026-08-07 through 2026-08-13. |

## 2. Compliance Metrics & Thresholds

- **Submission Deadline** = `received_at` must be $\le$ `business_date` + 1 day at 07:00:00; submissions arriving later are flagged `LATE`.
- **Weekly Compliance Rate** = COUNT(`submission_status = 'ON_TIME'`) / COUNT(`submission_status`) across the 84 franchisee-days in the cycle.

## 3. Status Encodings

| Stored value | Meaning | Compliant |
| --- | --- | --- |
| `ON_TIME` | Received by 07:00:00 next day (76 week records / 138 dataset total). | Yes |
| `LATE` | Received after next-day 07:00:00 deadline (8 week records / 18 dataset total). | No |

## 4. Late Report Submissions (Week Ending 2026-08-14)

| Franchisee ID | Franchisee Name | Store Code | Business Date | Received At | Status |
| --- | --- | --- | --- | --- | --- |
| 2 | Summit Brews Group | f02 | 2026-08-07 | 2026-08-09 08:00:00 | LATE |
| 3 | Pioneer Valley Roasters | f03 | 2026-08-07 | 2026-08-09 08:00:00 | LATE |
| 5 | Evergreen Cafe Group | f05 | 2026-08-09 | 2026-08-11 08:00:00 | LATE |
| 10 | Bay Area Coffee Ventures | f10 | 2026-08-09 | 2026-08-11 08:00:00 | LATE |
| 6 | Highland Espresso Corp | f06 | 2026-08-10 | 2026-08-12 08:00:00 | LATE |
| 8 | Soundside Beverages | f08 | 2026-08-10 | 2026-08-12 08:00:00 | LATE |
| 10 | Bay Area Coffee Ventures | f10 | 2026-08-11 | 2026-08-13 08:00:00 | LATE |
| 1 | Cascade Coffee Partners | f01 | 2026-08-13 | 2026-08-15 08:00:00 | LATE |

## 5. Reporting Caveats

- All 12 active franchisees (`f01`–`f12`) submitted reports for every date in the cycle; no submissions were missing.
- Bay Area Coffee Ventures (`f10`) recorded multiple late submissions during this single week (2026-08-09 and 2026-08-11).
- Prior cycle late reports (10 records across business dates 2026-08-01 through 2026-08-06) are archived in `view_weekly_franchise_compliance_2026_08_07`.