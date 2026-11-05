# Region 2 Weekly Performance Review - Week Ending 2026-08-28 18:00:00

## 1. Terminology

| Term | Definition |
| --- | --- |
| Store Sales Pacing | Gross receipt pacing tracked via `rpt_daily_sales_by_region` and `agg_sales_region_day` against `fin_mart_budget_vs_actual`. |
| District Labor Target | Scheduled vs actual labor cost evaluated across 6 districts via `agg_labor_store_day` and `int_labor_cost`. |
| Audit Compliance | Sanitation and regulatory compliance measured by `sanitation_checks` and `health_inspections` findings. |
| Franchise Compliance | Daily sales and pack adherence across 12 operators logged in `view_weekly_franchise_compliance_2026_08_28`. |

## 2. Metric Formulas and Thresholds

- **Daily Sales Pacing** = SUM(`fct_receipts.net_amount`) ÷ `fin_mart_budget_vs_actual.budget_amount`; measured across 60 rows in `rpt_daily_sales_by_region`.
- **Labor Target Utilization** = `int_labor_cost.total_cost` ÷ `agg_labor_store_day.target_cost`, tracking 160 store-day rows ($172,498.75 actual cost across window 2026-08-08 to 2026-08-27); alert threshold > 1.05.
- **Franchise Reporting Adherence** = COUNT(`franchise_daily_sales_reports.report_id`) ÷ 324 expected reports; threshold is 100% (current gross revenue recorded: $18,732.00).
- **Inspection Finding Rate** = COUNT(`inspection_findings.finding_id`) ÷ COUNT(`health_inspections.inspection_id`); target is 0.0 (baseline: 3 findings logged on 1 inspection on 2026-08-10).

## 3. Status Encodings

| Stored value | Meaning | Regional reporting treatment |
| --- | --- | --- |
| `ACTIVE` | Store or franchise territory currently trading (26 stores, 12 agreements). | Counts toward pacing base |
| `CLOSED` | Terminated or non-trading store (0 records in `store_closures`). | Excluded from pacing base |
| `RESOLVED` | Completed sanitation checks (448 rows) or settled drawer counts (504 rows). | Counts toward audit pass rate |
| `ESCALATED` | Open customer care issues (643 rows in `cs_escalations`). | Counts toward risk score |

## 4. Reporting Caveats

- Tables `store_audits`, `store_tasks`, and `labor_targets` contain 0 rows; labor pacing queries must join `agg_labor_store_day` directly to `int_labor_cost`.
- Operational reporting for `franchise_daily_sales_reports` spans 2026-08-01 through 2026-08-27; August 28 data is incomplete at simulation cut-off (2026-08-28 17:00:00).
- Audit findings reflect exactly 1 health inspection event (2026-08-10 10:00:00) with 3 findings; district internal audit tables are unpopulated.
- Backfill pipeline logged 6 errors in `wh_backfill_errors` out of 126 queued jobs between 2026-08-16 and 2026-08-21.