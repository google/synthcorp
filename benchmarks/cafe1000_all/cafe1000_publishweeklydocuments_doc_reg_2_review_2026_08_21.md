# Region 2 Weekly Performance Review - Week Ending 2026-08-21 18:00:00

## Business Terminology

| Term | Definition |
| --- | --- |
| Pacing Rate | Ratio of completed POS receipts in `receipts` against expected weekly volume across active registers. |
| District Labor Target | Scheduled labor hours recorded in `shift_assignments` relative to punched hours in `time_punches`. |
| Audit Compliance | Sanitation and safety log completion tracked via `sanitation_checks` and `health_inspections`. |
| Franchise Settlement | Daily report gross totals recorded in `franchise_daily_sales_reports` across 12 franchisees. |

## Bespoke Metric Formulas and Thresholds

- **Store Gross Revenue Pace**: SUM(`receipts.total_amount`) across completed transactions. Region pacing targets an average ticket floor of $11.05 against ground-truth regional volume.
- **District Labor Utilization**: SUM(`int_labor_hours.regular_hours` + `int_labor_hours.overtime_hours`) ÷ SUM(`sched_shifts.planned_hours`). Flag red if ratio exceeds 1.05 or overtime crosses 40 hours per store.
- **Audit Compliance Score**: COUNT(`sanitation_checks.check_id`) ÷ scheduled checks (target 336 checks per period). Failure triggers inspection escalations via `inspection_findings`.
- **Franchise Daily Compliance**: COUNT(`franchise_daily_sales_reports.report_id`) per territory; requires exactly 20 daily sales submissions per store per 20-day window ($13,976.00 gross benchmark).

## Status Encodings

| Stored Value | Meaning | Counts Toward Targets |
| --- | --- | --- |
| `ACTIVE` | Store or register actively open and trading. | Yes |
| `COMPLETED` | Fully settled receipt or shift punch. | Yes |
| `VOID` | Voided transaction logged in `receipt_voids` (316 rows). | No |
| `REFUND` | Reversal recorded in `refunds` (40 rows, $264.00 total). | No |
| `FLAGGED` | Audit deficit logged in `inspection_findings` (3 rows). | No |

## Reporting Caveats

- Operating window for `pos_z_reports` closes at 2026-08-20; transactions after 2026-08-20 23:59:59 appear only in raw staging tables (`pos_tickets_raw`).
- `store_audits` contains 0 rows; compliance audits rely strictly on `sanitation_checks` (336 rows) and `health_inspections` (1 row on 2026-08-10).
- Time zone handling is pinned to `America/Los_Angeles` across all 26 store locations in `dim_store`.
- Single health inspection logged on 2026-08-10 produced 3 citations in `inspection_findings`; follow-up reinspection was due 2026-08-11.