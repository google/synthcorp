# Region 1 Weekly Performance Review - Week Ending 2026-08-14 18:00:00

## Terminology

| Term | Definition |
| --- | --- |
| Sales Pacing | Cumulative gross sales across stores evaluated against target for the review window (2026-08-08 to 2026-08-13). |
| Labor Target | Allowable labor expenditure calculated from `int_labor_cost` versus store gross sales. |
| Audit Compliance | Adherence score derived from sanitary checks and health inspection records. |
| Flash Summary | Daily store sales register aggregation logged in `view_daily_sales_flash_summary_*`. |

## Metrics & Thresholds

- **Sales Pacing Variance** = (SUM(`fct_receipts.gross_amount`) − `target_sales`) ÷ `target_sales`; flagged yellow if variance is between -0.05 and 0.00, red if < -0.05.
- **District Labor Ratio** = SUM(`int_labor_cost.gross_amount`) ÷ SUM(`int_daily_store_sales.gross_amount`); district ceiling is 0.28 (week-to-date total $53,501.00 labor cost across 48 store-days).
- **Audit Defect Density** = COUNT(`inspection_findings.finding_id`) ÷ COUNT(`health_inspections.inspection_id`); Region 1 logged 3 findings across 1 health inspection on 2026-08-10.
- **Comp Ratio** = SUM(`rpt_shift_comp_ratio_daily.comp_amount`) ÷ SUM(`rpt_shift_comp_ratio_daily.gross_amount`); threshold ceiling is 0.02.

## Status Encodings

| Stored value | Meaning | Counts toward review |
| --- | --- | --- |
| `completed` | Fully settled receipt in `fct_receipts` (4,565 rows, $53,131.26). | Yes |
| `voided` | Voided before handover in `receipt_voids` (210 rows). | No |
| `refunded` | Reversed ticket in `refunds` (24 rows, $104.00). | No |
| `ZREL` | Inactive customer status in `view_member_zrel_count_*`. | No |

## Reporting Caveats

- Operating window closes at 2026-08-14 17:00:00; transactions between 17:00:00 and 18:00:00 are unposted.
- Dedicated operational audit tables (`store_audits`, `store_audit_items`, `franchise_audits`) have 0 rows; compliance relies strictly on `health_inspections` (1 row) and `sanitation_checks` (224 rows).
- Franchise reporting tables (`franchise_daily_sales_reports`, 156 rows, $9,068.00) run only through 2026-08-13.
- Table `labor_daily_summary_by_store` has 16 rows covering 2026-08-07 to 2026-08-14; unassigned shifts are excluded from store totals.