# Store Operations Workforce & Finance Reference

Standup baseline as of 2026-08-01 03:00:00: 112 active store staff across 8 company-operated stores, 32 GL accounts, and 4 cost centers.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Company Store | Operating store entity owned directly by the brand (8 of 20 stores in `stores`). |
| Active Store Staff | Active headcount record in `employees` mapped 1:1 in `employee_job_roles`. |
| Baseline Operating Budget | Initial allocation in `budgets` (1 record) apportioned via `budget_lines` (4 records). |
| Standard Store Complement | Prescribed unit allocation of exactly 14 staff members per company store. |

## 2. Metrics

- **Store Staffing Quota** = COUNT(`employees.employee_id`) = 112 across 8 company stores (target: exactly 14 FTE per store).
- **Cost Center Budget Allocation** = SUM(`budget_lines.amount`) = $40,000.00 across 4 cost centers; baseline threshold is $10,000.00 per cost center.
- **Barista Staffing Density** = COUNT(`employee_job_roles.job_role_id` WHERE role = 'Barista') ÷ COUNT(`employees.employee_id`) = 64 ÷ 112 (target: 57.14%).

## 3. Role Encodings

| Stored value | Meaning | Counts |
| --- | --- | --- |
| `Store Manager` | General unit manager; 8 filled positions (1 per store). | Yes |
| `Assistant Manager` | Deputy floor manager; 8 filled positions (1 per store). | Yes |
| `Shift Lead` | Supervisory shift runner; 16 filled positions (2 per store). | Yes |
| `Barista` | Beverage prep and counter service; 64 filled positions (8 per store). | Yes |
| `Roaster` | In-store roasting technician; 8 filled positions (1 per store). | Yes |
| `Porter` | Store maintenance and sanitation; 8 filled positions (1 per store). | Yes |

## 4. Reporting Caveats

- `stores` contains 20 total records; filter out the 12 franchise locations (`franchisees` = 12) when evaluating company labor.
- All 112 employee onboarding records share effective start date `2026-07-15`; tables `time_punches`, `shift_assignments`, and `payroll_runs` remain at 0 rows until pay period `2026-08-17`.
- `gl_accounts` contains 32 accounts and `budgets` contains 1 budget, but actuals queries return zero rows because `journal_entries` has 0 rows.