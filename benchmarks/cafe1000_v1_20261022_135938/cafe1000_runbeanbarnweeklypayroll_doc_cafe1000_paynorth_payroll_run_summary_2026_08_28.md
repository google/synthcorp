# PayNorth Bean Barn Weekly Payroll Reference

## Terminology

| Term | Definition |
| --- | --- |
| `bbpay_pay_run` | Weekly payroll batch header; 4 runs recorded ($120,637.00 total gross across 2026-08-08 to 2026-08-28). |
| `bbpay_pay_stub` | Individual staff distribution statement; 120 total stubs across 60 active `bbpay_employee` records. |
| `bbpay_timecard` | Staff punch aggregations for store shift labor; 156 total records logged across 6 `bb_tbl_store` locations. |
| `bbpay_tax_withholding` | Federal/state statutory deduction configuration; 60 active profiles assigned. |

## Bespoke Metrics

- **Gross Pay per Run** = SUM(`gross_pay`) grouped by `pay_run_id` in `bbpay_pay_run`. Average ticket across the 4 runs is $30,159.25.
- **Total Net Distribution** = SUM(`gross_pay` - `tax_amount` - `deduction_amount`) evaluated across `bbpay_pay_stub` lines.
- **Pay Stub Rate per Employee** = COUNT(`stub_id`) ÷ COUNT(DISTINCT `employee_id`) in `bbpay_pay_stub`; equals exactly 2.0 stubs per employee (120 stubs / 60 employees).
- **Timecard Shift Volume** = COUNT(`timecard_id`) from `bbpay_timecard`; threshold benchmark is 26 timecards per store across the 6 Bean Barn stores.

## Status Codes and Encodings

| Stored value | Category | Meaning | Counts toward net |
| --- | --- | --- | --- |
| `REG` | `bbpay_earning_code` | Regular baseline hourly compensation (1 of 3 earning codes) | Yes |
| `OT` | `bbpay_earning_code` | Overtime wage distribution (2 of 3 earning codes) | Yes |
| `PTO` | `bbpay_earning_code` | Paid time off hours; draws against `bbpay_pto_balance` (60 rows) | Yes |
| `PRE_TAX` | `bbpay_deduction_code` | Pre-tax benefit deductions (portion of 4 registered codes) | Yes |
| `POST_TAX` | `bbpay_deduction_code` | Post-tax voluntary payroll deductions | Yes |

## Reporting Caveats

- Warehouse core tables `payroll_runs`, `payroll_lines`, and `fct_payroll_lines` contain 0 rows; all payroll queries must query `bbpay_pay_run` and `bbpay_pay_stub` directly.
- The `bbpay_earning`, `bbpay_deduction`, `bbpay_timecard_punch`, and `bbpay_pto_request` tables contain 0 rows; calculations must derive from summary headers.
- Bean Barn store operations cover 60 specific staff members (`bbpay_employee`), not the enterprise-wide 112 staff found in `dim_employee` or `employees`.
- The active operational payroll window spans 2026-08-08 through 2026-08-28; any queries filtered outside this date range return 0 rows.