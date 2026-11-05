# Store s02 Opening and Closing Operational Reference

Store s02 operational checklist rules for morning store opening, evening register settlement verification, and daily sanitation execution.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Opening Task | Mandatory preparation routine starting at 05:30 shift opening, including equipment power and temp checks. |
| Z-Report | End-of-day register closure record in `pos_s02_z_reports` finalizing daily store sales and tenders. |
| Drawer Reconciliation | Settlement step pairing physical counts in `cash_drawer_counts` against `register_reconciliations`. |
| Sanitation Check | Routine hygiene audit recorded in `sanitation_checks` covering food prep surfaces and equipment. |

## 2. Settlement & Compliance Metrics

- **Register Cash Variance** = `actual_amount` − `expected_amount` read from `cash_drawer_counts` and `register_reconciliations`. Tolerance is $0.00; aggregate network variance is -$20.00 across 54 rows in `int_cash_variances`.
- **Z-Report Settlement Match** = SUM(`pos_s02_tenders.amount`) − SUM(`pos_s02_z_reports.total_amount`). Reconciles $12,868.25 across 1,210 tenders against 30 Z-reports for store s02.
- **Sanitation Routine Execution** = COUNT(`sanitation_checks.check_id`) within date window 2026-08-01 to 2026-08-11 (176 total chain checks recorded).

## 3. Checklist Encodings

| Stored value | Meaning | Counts toward completion |
| --- | --- | --- |
| `RECONCILED` | Register drawer balanced and settled against Z-report | Yes |
| `COMPLETED` | Opening or sanitation routine verified by on-duty lead | Yes |
| `EXCURSION` | Temperature or sanitation reading outside acceptable tolerances | No |
| `PENDING` | Shift open or register active; pending closing counts | No |

## 4. Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 rows; task verification queries must join directly against `sanitation_checks`, `pos_s02_z_reports`, and `cash_drawer_counts`.
- Store s02 operational data covers 1,263 tickets ($12,168.30) and 30 Z-reports spanning 2026-08-01 through 2026-08-10.
- All timestamps reflect the store's local `America/Los_Angeles` timezone with shift templates starting at 05:30.
- Network register settlement tables (`register_sessions`, `cash_drawer_counts`, `register_reconciliations`) contain exactly 198 rows each through 2026-08-11.