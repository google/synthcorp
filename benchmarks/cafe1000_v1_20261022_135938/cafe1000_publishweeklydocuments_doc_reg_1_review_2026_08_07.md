# Region 1 Weekly Performance Review - Week Ending 2026-08-07 18:00:00

## Terminology

| Term | Definition |
| --- | --- |
| Sales Pacing | Cumulative gross receipts tracked across 20 stores (8 corporate, 12 franchise) relative to the week's operational window. |
| District Labor Target | Scheduled labor fulfillment verified by comparing `shift_assignments` against recorded `time_punches`. |
| Audit Compliance | Adherence to procedural checklists evaluated via `sanitation_checks` and `view_weekly_franchise_compliance_2026_08_07`. |

## Metric Formulas and Thresholds

- **Corporate Gross Sales** = SUM(`receipts.amount`); evaluates corporate pacing across 5,320 transactions totaling $48,729.75 (average ticket $9.16) for units `pos_s01` through `pos_s08`.
- **Franchise Daily Sales** = SUM(`franchise_daily_sales_reports.gross_sales`); aggregates 72 reports totaling $4,096.00 (average ticket $56.89) across 12 franchisees (`fr_f01` through `fr_f12`).
- **Labor Punch Adherence** = COUNT(`time_punches.id`) ÷ COUNT(`shift_assignments.id`); evaluated against 417 time punches across 417 shift assignments (target: 100.0%).
- **Sanitation Audit Completion** = COUNT(`sanitation_checks.id`); target is 14 logs per corporate unit, totaling 112 executed records for the 7-day period.

## Reporting Caveats

- Simulation snapshot closed at 2026-08-07 17:00:00; receipts and labor punches for the final hour prior to 18:00:00 are not reflected.
- `franchise_daily_sales_reports` spans 2026-08-01 to 2026-08-06 (72 rows); Friday 2026-08-07 franchise figures have not yet posted.
- Formal inspection tables (`store_audits`, `store_audit_items`, `health_inspections`) contain 0 rows; compliance audits rely entirely on store-level sanitation checklists and the 72-row weekly compliance view.
- POS reconciliation totals reflect 103 `pos_z_reports` totaling $41,938.16 across 8 corporate stores through 2026-08-06.