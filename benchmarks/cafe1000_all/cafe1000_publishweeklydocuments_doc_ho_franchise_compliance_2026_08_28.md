# Head Office Franchise Compliance Report - Week Ending 2026-08-28 18:00:00

## Terminology

| Term | Definition |
| --- | --- |
| Daily Report | Row in `franchise_daily_sales_reports` submitted by a franchisee for a single operating date. |
| Compliance Window | Business dates 2026-08-21 through 2026-08-27 evaluated for the weekly compliance cycle. |
| Standard Cutoff | 07:00:00 local time on the day immediately following `business_date`. |

## Bespoke Metric Formulas and Thresholds

- **On-Time Rate** = `COUNT(CASE WHEN submission_status = 'ON_TIME' THEN 1 END) / COUNT(*)`, reading `submission_status` from `franchise_daily_sales_reports`.
- **Late Threshold** = Flagged `submission_status = 'LATE'` when `received_at > business_date + INTERVAL '1 day 07:00:00'`.

## Status Code Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `ON_TIME` | Daily report received on or before 07:00:00 following `business_date` | Yes |
| `LATE` | Daily report received after the 07:00:00 cutoff | No |

## Late Daily Reports (2026-08-21 to 2026-08-27)

| Store Code | Franchisee Name | Business Date | Received At | Stored Status |
| --- | --- | --- | --- | --- |
| `f02` | Summit Brews Group | 2026-08-22 | 2026-08-24 08:00:00 | `LATE` |
| `f03` | Pioneer Valley Roasters | 2026-08-22 | 2026-08-24 08:00:00 | `LATE` |
| `f05` | Evergreen Cafe Group | 2026-08-22 | 2026-08-24 08:00:00 | `LATE` |
| `f12` | Golden State Roasters | 2026-08-22 | 2026-08-24 08:00:00 | `LATE` |
| `f10` | Bay Area Coffee Ventures | 2026-08-23 | 2026-08-25 08:00:00 | `LATE` |
| `f04` | Redwood Retail Operators | 2026-08-26 | 2026-08-28 08:00:00 | `LATE` |
| `f10` | Bay Area Coffee Ventures | 2026-08-27 | 2026-08-29 08:00:00 | `LATE` |

## Reporting Caveats

- Exactly 7 of 84 daily submissions across the 12 franchisees were flagged `LATE` for the week.
- Franchisee `f10` incurred two late submissions during the cycle (`business_date` 2026-08-23 and 2026-08-27).
- The `received_at` timestamp `2026-08-29 08:00:00` for `f10` (business date 2026-08-27) posts past the report cutoff `2026-08-28 18:00:00`.