# PeopleHR Raw Landing Zone Architecture & Data Dictionary

As of simulation timestamp 2026-08-01 05:00:00, all 14 `pplhr_*` SaaS raw landing zone tables hold 0 rows, awaiting scheduled batch extraction to map against the 112 operational records in `employees` (established 2026-07-15).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Landing Zone | 14 raw ingest tables (`pplhr_*`) staging unparsed PeopleHR API extract payloads. |
| Source Employee ID | Alphanumeric source identifier in `pplhr_employees` resolving to UUID `employees.employee_id`. |
| Batch Snapshot | Truncate-and-load extraction keyed by timestamp; replaces staging contents on each run. |
| Compensation Map | Junction in `pplhr_payroll_employee_compensations` binding run IDs to distinct wage types. |

## 2. Ingestion & Reconciliation Metrics

- **Landing Ingestion Coverage** = COUNT(`pplhr_employees.employee_id`) ÷ COUNT(`employees.employee_id`). Target is 1.00; current value is 0.00 (0 landing rows vs. 112 operational employees).
- **Gross Compensation Variance** = SUM(`pplhr_payroll_employee_compensations.amount`) − SUM(`payroll_lines.amount`). Variance > $0.00 triggers an extraction pipeline halt.
- **Unmapped Location Count** = COUNT(`pplhr_locations.location_id`) WHERE NOT EXISTS in `stores.store_id` (20 stores total). Threshold is 0 unmapped sites.

## 3. Status Encodings

| Stored value | Meaning | Counts toward active headcount |
| --- | --- | --- |
| `ACTIVE` | Normal working status | Yes |
| `LEAVE` | Approved leave of absence | Yes |
| `SUSPENDED` | Administrative or compliance hold | No |
| `TERMINATED` | Employment ended; requires row in `pplhr_terminations` | No |

## 4. Reporting Caveats

- All 14 raw landing tables (`pplhr_employees`, `pplhr_compensations`, `pplhr_jobs`, `pplhr_locations`, `pplhr_payrolls`, `pplhr_payroll_employee_compensations`, `pplhr_earning_types`, `pplhr_deductions`, `pplhr_garnishments`, `pplhr_time_off_policies`, `pplhr_time_off_activities`, `pplhr_benefits`, `pplhr_employee_benefits`, `pplhr_terminations`) hold 0 rows; queries return empty sets until batch ingestion runs.
- Production reporting must query operational `employees` (112 rows) and `employee_job_roles` (112 rows), not landing tables.
- Source strings for primary keys convert to synthetic UUIDs only upon ELT transformation into core warehouse tables.
- A `TERMINATED` status without an associated `pplhr_terminations` record fails referential integrity checks during staging transform.