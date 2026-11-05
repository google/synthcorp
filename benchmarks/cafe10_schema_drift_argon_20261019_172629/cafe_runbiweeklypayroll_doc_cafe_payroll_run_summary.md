# Cafe Payroll Run Summary — 2026-08-01 to 2026-08-14

Biweekly pay period 2026-08-01 through 2026-08-14, executed on 2026-08-14 at 17:00:00 across 8 `employees` and 56 `shift_assignments`.

## 1. Terminology

| Term | Definition |
| --- | --- |
| `salaried_manager_hours` | Fixed 80.0 hours per biweekly period assigned to the `store manager` role, which works no counter shifts. |
| `deduction_rate` | Flat 18% (0.18) withholding rate applied to `gross_pay` for all employees. |
| Counter shift | A row in `shift_assignments` allocated to `shift lead` or `barista` roles. |

## 2. Payroll Formulas

- **hours** = `SUM(shift_assignments.scheduled_hours)` for 2026-08-01 through 2026-08-14; overridden to `salaried_manager_hours` (80.0) when `employees.job_role = 'store manager'`.
- **gross_pay** = `hours * employees.hourly_rate`.
- **deductions** = `ROUND(gross_pay * 0.18, 2)`.
- **net_pay** = `gross_pay - deductions`.

## 3. Job Role Encodings

| Stored value | Meaning | Counter shifts (`shift_assignments`) | Hourly rate |
| --- | --- | --- | --- |
| `store manager` | Salaried store manager (1 employee) | No (0 shifts; credited 80.0 hours) | $28.00 |
| `shift lead` | Hourly supervisory lead (2 employees) | Yes (31 shifts total) | $21.00 |
| `barista` | Hourly counter staff (5 employees) | Yes (25 shifts total) | $17.50 |

## 4. Employee Payroll Register (2026-08-01 to 2026-08-14)

| employee_id | full_name | job_role | hourly_rate | shifts_scheduled | hours | gross_pay | deductions | net_pay |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Simone Beaulieu | `store manager` | $28.00 | 0 | 80.0 | $2,240.00 | $403.20 | $1,836.80 |
| 2 | Mateo Villanueva | `shift lead` | $21.00 | 16 | 72.0 | $1,512.00 | $272.16 | $1,239.84 |
| 3 | Hannah Gallagher | `shift lead` | $21.00 | 15 | 67.5 | $1,417.50 | $255.15 | $1,162.35 |
| 4 | Tariq Al-Mansoor | `barista` | $17.50 | 2 | 9.0 | $157.50 | $28.35 | $129.15 |
| 5 | Devon Brooks | `barista` | $17.50 | 6 | 27.0 | $472.50 | $85.05 | $387.45 |
| 6 | Chloe Lindqvist | `barista` | $17.50 | 4 | 18.0 | $315.00 | $56.70 | $258.30 |
| 7 | Marcus Vance | `barista` | $17.50 | 6 | 27.0 | $472.50 | $85.05 | $387.45 |
| 8 | Elena Rostova | `barista` | $17.50 | 7 | 31.5 | $551.25 | $99.22 | $452.03 |
| **Total** | **8 employees** | — | — | **56** | **332.0** | **$7,138.25** | **$1,284.88** | **$5,853.37** |

## 5. Reporting Caveats

- Using an inner join between `employees` and `shift_assignments` drops `employee_id = 1` (Simone Beaulieu) because the `store manager` has 0 scheduled shifts.
- Company-wide `deductions` ($1,284.88) is the sum of per-employee rounded deductions (`ROUND(gross_pay * 0.18, 2)`), which differs by $0.01 from `ROUND(7138.25 * 0.18, 2)` ($1,284.89) due to `employee_id = 8` ($551.25 × 0.18 = $99.225 → $99.22).