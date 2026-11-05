# Cafe 1000 — Employee Benefits Summary Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| Benefit Plan | Plan defined in `benefit_plans` (4 active catalog records across medical, dental, vision, and wellness). |
| Qualified Employee | Active personnel record in `employees` (112 headcount) assigned via `employee_job_roles`. |
| Safe Harbor Match | Direct company match on employee retirement contributions processed via payroll. |
| In-Store Benefit | Point-of-sale price reduction for eligible employees on approved store merchandise and beverages. |

## 2. Benefit Formulas and Thresholds

- **401(k) Match** = 100% match on first 3% of compensation plus 50% match on next 2% of compensation in `payroll_lines`; maximum company match is 4.0% of gross earnings.
- **Employer Healthcare Subsidy** = 80% of base premium schedule in `benefit_plans`; remaining 20% allocated to employee via `payroll_deductions`.
- **Wellness Allowance** = $250.00 per employee per quarter, allocated against General & Administrative expenses in `budget_lines`.
- **In-Store Discount** = 30% reduction on packaged goods in `products` (40 catalog items) and 100% reduction on shift beverages from `menu_items` (16 catalog items).

## 3. Benefit Plan Encodings

| Stored value | Meaning | Active in payroll |
| --- | --- | --- |
| `MED_HDHP` | High-Deductible Health Plan with HSA option; 1 of 4 `benefit_plans`. | Yes |
| `MED_PPO` | Preferred Provider Organization standard tier; 1 of 4 `benefit_plans`. | Yes |
| `DEN_BASE` | Preventive and comprehensive basic dental coverage; 1 of 4 `benefit_plans`. | Yes |
| `VIS_BASE` | Annual vision examination and hardware coverage; 1 of 4 `benefit_plans`. | Yes |

## 4. Reporting Caveats

- `benefit_enrollments` contains 0 rows as of simulation timestamp 2026-08-01 05:00:00; open enrollment records have not posted.
- `payroll_deductions` and `payroll_runs` contain 0 rows; benefits deductions take effect with the first pay cycle starting 2026-08-17 (`pay_periods` window: 2026-08-17 to 2026-08-31).
- Total departmental budget lines equal $40,000.00 across 4 `budget_lines` ($10,000.00 average ticket) supporting operational overhead.
- Benefit coverage applies exclusively to 112 company employees across 6 `job_roles`; independent franchisee personnel are excluded.