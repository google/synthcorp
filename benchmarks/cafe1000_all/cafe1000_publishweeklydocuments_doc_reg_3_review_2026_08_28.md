# Region 3 Weekly Performance Review - Week Ending 2026-08-28 18:00:00

## Terminology

| Term | Definition |
| --- | --- |
| Store Sales Pacing | Gross receipt accrual from `receipts` combined with franchise submissions in `franchise_daily_sales_reports`. |
| District Labor Target | Labor spend rate benchmarked using `int_labor_cost` against total hours in `int_labor_hours`. |
| Audit Compliance | Operational adherence tracked across franchise units via `view_weekly_franchise_compliance_2026_08_28`. |

## Metric Formulas and Thresholds

- **Store Sales Pacing**: SUM(`receipts.total_amount`) across 22,399 records ($263,248.00 total, $11.75 average ticket) plus SUM(`franchise_daily_sales_reports.gross_sales`) across 324 records ($18,732.00 total, $57.81 average ticket).
- **District Labor Cost Rate**: SUM(`int_labor_cost.amount`) ($172,498.75 across 160 rows) ÷ SUM(`int_labor_hours.hours`) (8,756.50 hours across 144 rows).
- **Audit Compliance Index**: Validated compliance rows ÷ 324 expected records in `view_weekly_franchise_compliance_2026_08_28`; minimum passing threshold is 100%.
- **Daily Void Pacing**: SUM(`rpt_void_rate_daily.amount`) ($2,865.50 across 176 records); alerts flag when store void rate exceeds 1.5% of gross sales.

## Status Encodings

| Stored Value | Meaning | Counts toward Metrics |
| --- | --- | --- |
| `COMPLETED` | Finalized POS transaction; 22,399 records in `receipts`. | Yes |
| `VOID` | Cancelled order; 414 records in `receipt_voids`. | No |
| `REFUND` | Settled return; 48 records in `refunds` totaling $352.00. | No |
| `ZREL` | Inactive status code defined in `dim_status_code` (8 total rows). | No |

## Reporting Caveats

- `labor_targets`, `store_audits`, and `store_audit_items` contain 0 rows; labor pacing and audit compliance rely strictly on `int_labor_cost` and `view_weekly_franchise_compliance_2026_08_28`.
- POS transaction feeds (`pos_tickets_raw`, `pos_z_reports`) and `franchise_daily_sales_reports` terminate on 2026-08-27, prior to the review close of 2026-08-28 18:00:00.
- `health_inspections` reflects exactly 1 inspection event (conducted 2026-08-10 10:00:00) with 3 records in `inspection_findings`.
- `view_weekly_sales_summary_2026_08_28` contains only 4 finalized weekly aggregation records.