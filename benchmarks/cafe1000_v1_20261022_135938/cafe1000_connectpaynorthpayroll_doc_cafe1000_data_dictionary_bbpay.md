# Bean Barn PayNorth Payroll Feed Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| Pay Run | Weekly payroll execution batch in `bbpay_pay_run` closed on Saturdays. |
| Earning Code | Compensation type definition stored in `bbpay_earning_code` (3 catalog rows). |
| Deduction Code | Pre- or post-tax withholding rule stored in `bbpay_deduction_code` (4 catalog rows). |
| Store Xref | Cross-reference mapping in `bb_store_to_store_xref` linking 6 Bean Barn stores to central store IDs. |

## 2. Bespoke Metrics

- **Gross Pay Run Batch Total** = SUM(`gross_amount`) from `bbpay_pay_run`; total sits at $84,950.00 across 2 batches ($42,475.00 average).
- **Feed Employee Coverage** = COUNT(`employee_id`) in `bbpay_employee`; currently 60 active records.
- **Tax Withholding Coverage** = COUNT(`employee_id`) in `bbpay_tax_withholding` ÷ COUNT(`employee_id`) in `bbpay_employee`; currently 1.0 (60 ÷ 60 records).
- **Active PTO Profile Count** = COUNT(`employee_id`) in `bbpay_pto_balance`; currently 60 employee balance rows.

## 3. Code Encodings

| Stored value | Meaning | Counts toward gross pay |
| --- | --- | --- |
| `REG` | Regular base hourly wages (`bbpay_earning_code`) | Yes |
| `OT` | Overtime rate premium earnings (`bbpay_earning_code`) | Yes |
| `PTO` | Paid time off compensation (`bbpay_earning_code`) | Yes |
| `MED` | Medical insurance deduction (`bbpay_deduction_code`) | No |
| `DENT` | Dental insurance deduction (`bbpay_deduction_code`) | No |
| `401K` | Retirement plan deduction (`bbpay_deduction_code`) | No |
| `GARN` | Legal wage garnishment (`bbpay_deduction_code`) | No |

## 4. Reporting Caveats

- Six transactional feed tables (`bbpay_pay_stub`, `bbpay_earning`, `bbpay_deduction`, `bbpay_timecard`, `bbpay_timecard_punch`, `bbpay_pto_request`) currently contain 0 rows.
- PayNorth feed covers 60 employees across 6 stores, while the central Roast & Ritual backoffice tracks 112 employees in `employees`.
- The feed records two executed cycles in `bbpay_pay_run` (2026-08-08 and 2026-08-15), while backoffice central `payroll_runs` contains 0 rows.
- Shift punch details for Bean Barn do not populate `bbpay_timecard_punch`, requiring backoffice joins to `time_punches` (905 rows) or `sched_time_clock` (852 rows).