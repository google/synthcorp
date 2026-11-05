# PayNorth Weekly Payroll Run Summary — Bean Barn

Weekly payroll processing for 60 Bean Barn employees (`bbpay_employee`) across 6 stores (`bb_tbl_store`) covering pay runs from 2026-08-08 to 2026-08-21.

## Terminology

| Term | Definition |
| --- | --- |
| Pay Run | Master settlement cycle in `bbpay_pay_run` (3 completed runs, $103,917.00 total gross). |
| Pay Stub | Employee-level statement record stored in `bbpay_pay_stub` (60 active stubs). |
| Timecard | Shift duration record in `bbpay_timecard` (72 logged records across 60 staff). |
| Tax Withholding | Statutory tax deduction recorded in `bbpay_tax_withholding` (60 total rows). |

## Bespoke Metric Formulas

- **Gross Compensation**: SUM(`gross_amount`) from `bbpay_pay_run`; evaluated at $103,917.00 total across 3 runs (mean $34,639.00 per run).
- **Hours Worked**: SUM(`regular_hours` + `overtime_hours`) read from `bbpay_timecard` (72 records across 6 stores).
- **Total Net Distribution**: SUM(`gross_pay` - `tax_withheld` - `deductions`) read from `bbpay_pay_stub`.
- **Withholding Rate**: SUM(`tax_amount`) from `bbpay_tax_withholding` divided by SUM(`gross_pay`) from `bbpay_pay_stub`.

## Category Encodings

| Stored Code Type | Count | Scope / Purpose | Counts toward Distribution |
| --- | --- | --- | --- |
| `bbpay_earning_code` | 3 codes | Base pay, overtime, and holiday hours. | Adds to Gross |
| `bbpay_deduction_code` | 4 codes | Benefits, pretax retirement, posttax adjustments. | Subtracts from Gross |
| `bbpay_pay_run` | 3 runs | Completed payroll cycles (2026-08-08 .. 2026-08-21). | Yes |
| `bbpay_pto_balance` | 60 rows | Current PTO accruals across active store staff. | Informational only |

## Reporting Caveats

- Corporate tables `payroll_runs` and `payroll_lines` contain 0 records; all Bean Barn payroll queries must target `bbpay_pay_run` and `bbpay_pay_stub`.
- Itemized tables `bbpay_earning` and `bbpay_deduction` have 0 records; gross pay and deductions must be derived from `bbpay_pay_stub` and `bbpay_tax_withholding`.
- `bbpay_timecard` contains 72 records for 60 employees, indicating 12 dual-store or supplemental period adjustments.
- Store mapping must join `bb_store_to_store_xref` (6 rows) to reconcile `bbpay_employee` assignments with primary `stores`.