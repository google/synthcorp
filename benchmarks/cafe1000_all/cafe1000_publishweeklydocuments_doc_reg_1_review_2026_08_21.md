# Region 1 Weekly Performance Review - Week Ending 2026-08-21 18:00:00

## 1. Terminology

| Term | Definition |
| --- | --- |
| Store Sales Pacing | Net sales pacing calculated from store registers against weekly run-rates. |
| District Labor Target | Actual labor cost benchmarked against store gross receipt totals. |
| Franchise Compliance | Operational submission pacing tracked across 12 franchisees and 240 sales filings. |
| Audit Compliance | Statutory health inspections and inspection findings tracking. |

## 2. Metric Formulas and Thresholds

- **Net Sales Pacing** = SUM(`receipts.amount`) − SUM(`refunds.amount`). Reads 16,112 `receipts` ($178,032.88 gross, $11.05 average ticket) and 40 `refunds` ($264.00 gross); threshold requires positive pacing against regional budget.
- **Labor Efficiency Ratio** = SUM(`int_labor_cost.amount`) ÷ SUM(`receipt_payments.amount`). Reads $116,093.75 across 104 `int_labor_cost` records and $189,211.50 across 15,551 `receipt_payments` records; benchmark ceiling is 0.62.
- **Franchise Audit Compliance Rate** = COUNT(`view_weekly_franchise_compliance_2026_08_21.id`) ÷ target expected logs. Reads 240 compliance rows across 240 `franchise_daily_sales_reports` records ($13,976.00 total, $58.23 average ticket); compliance threshold is 100%.
- **Inspection Severity Score** = COUNT(`inspection_findings.id`) per store from `health_inspections`. Reads 1 health inspection record on 2026-08-10 with 3 inspection findings; threshold is 0 open findings.

## 3. Status Encodings

| Stored value | Meaning | Counts toward review |
| --- | --- | --- |
| `ACTIVE` | Active store location across the 26 properties and 26 leases. | Yes |
| `ZREL` | Active loyalty release standing logged in member snapshots. | Yes |
| `VOID` | Cancelled register item logged in `receipt_voids` (316 rows). | No |
| `REFUND` | Processed refund request logged in `refund_requests` (316 rows, $3,776.00). | No |

## 4. Reporting Caveats

- `int_labor_hours` covers 88 records and 5,508.00 hours ending 2026-08-19, excluding unfinalized time punches from 2026-08-20 and 2026-08-21.
- Franchise sales logs in `franchise_daily_sales_reports` span 2026-08-01 through 2026-08-20; the closing Friday (2026-08-21) is pending final submission.
- Internal table `store_audits` contains 0 rows; compliance audits rely strictly on `health_inspections` (1 inspection, 3 findings) and `view_weekly_franchise_compliance_2026_08_21`.
- Online ordering (`online_orders`: 4,590 rows, $39,193.25) settles across external delivery partners and is segregated from in-store POS register reconciliation (`cash_drawer_counts`: 378 rows).