# Region 1 Weekly Performance Review - Week Ending 2026-08-28 18:00:00

## Terminology

| Term | Definition |
| --- | --- |
| Sales Pacing | Cumulative gross sales measured against district budget lines ($40,000.00 total across 4 budget lines). |
| Labor Target Variance | Actual recorded labor from `time_punches` evaluated against scheduled shifts in `shift_assignments`. |
| Franchise Compliance Pack | Weekly operational submission tracked in `view_weekly_franchise_compliance_2026_08_28`. |
| Audit Finding | Health or inspection exception recorded in `health_inspections` and `inspection_findings`. |

## Metric Formulas and Thresholds

- **Store Sales Pacing (%)** = SUM(`receipts.amount` or `franchise_daily_sales_reports.gross_sales`) ÷ `budget_lines.amount`; target pacing is ≥ 100.0%.
- **District Labor Variance (%)** = (SUM(`int_labor_hours.hours`) − SUM(`shift_assignments.shift_hours`)) ÷ SUM(`shift_assignments.shift_hours`); target threshold is ±2.0%.
- **Audit Compliance Rate (%)** = COUNT(compliant entries) ÷ 324 records in `view_weekly_franchise_compliance_2026_08_28`; target compliance threshold is ≥ 95.0%.
- **Average Ticket Baseline** = SUM(`receipts.amount`) ÷ COUNT(`receipts.receipt_id`); standard corporate baseline is $11.75 (across 22,399 receipts) and $57.81 for franchise reports (across 324 reports).

## Status Encodings

| Stored Value | Meaning | Counts Toward Review |
| --- | --- | --- |
| `COMPLIANT` | Completed pack submitted without unresolved inspection issues. | Yes |
| `NON_COMPLIANT` | Missing daily report or unresolved entry in `inspection_findings`. | No |
| `PENDING_REVIEW` | Daily sales reported but weekly audit reconciliation incomplete. | No |
| `ZREL` | Zero-release member flag from `view_member_zrel_count_2026_08_28`. | No |

## Reporting Caveats

- `store_audits` contains 0 rows; compliance reporting relies strictly on `view_weekly_franchise_compliance_2026_08_28` (324 rows) and `inspection_findings` (3 rows).
- `labor_targets` contains 0 rows; labor models must benchmark directly against `shift_assignments` (1,682 rows) and `time_punches` (1,682 rows).
- The operational window for `franchise_daily_sales_reports` ends 2026-08-27; review calculations cover 27 daily sales records per franchise unit.
- The 26 total stores span 3 regions and 6 districts; Region 1 queries must explicitly filter store assignments to avoid pulling Regions 2 and 3 data.