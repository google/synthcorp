# Store s02 Opening and Closing Checklist Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| Opening Checklist | Shift start routine beginning at shift template `05:30` covering equipment setup and food safety logs. |
| Z-Report | Final end-of-day register settlement record stored in `pos_s02_z_reports`. |
| Drawer Reconciliation | Settlement variance between physical `cash_drawer_counts` and system expected tender in `register_reconciliations`. |
| Sanitation Routine | Hygiene checks and line sanitization logs stored in `sanitation_checks`. |

## 2. Metric Formulas and Thresholds

- **Drawer Cash Variance** = `actual_amount` − `expected_amount` from `register_reconciliations`; tolerance target is $0.00.
- **Store s02 Average Ticket** = SUM(`total_amount`) ÷ COUNT(`ticket_id`) from `pos_s02_tickets`; ground truth evaluates to $8.75 across 617 tickets ($5,395.98 gross).
- **Grinder Calibration Setting** = Setting dial value stored in `grinder_calibrations`; valid operating bounds are 18.0 to 38.0.
- **Tender Settle Ratio** = COUNT(`pos_s02_tenders`) ÷ COUNT(`pos_s02_tickets`) = 595 ÷ 617 (0.964).

## 3. Status and Checklist Verification Sources

| Stored source | Operational meaning | Counts toward financial close |
| --- | --- | --- |
| `pos_s02_z_reports` | Register daily settlement reports (15 rows, 2026-08-01 to 2026-08-05). | Yes |
| `cash_drawer_counts` | Physical cash audit drawer counts (108 records system-wide). | Yes |
| `sanitation_checks` | Sanitation protocol compliance records (96 records system-wide). | No |
| `temperature_readings` | Cold storage temperature audit readings (384 records system-wide). | No |

## 4. Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 rows; checklist audit queries must join directly against `sanitation_checks`, `temperature_readings`, and `pos_s02_z_reports`.
- As of simulation timestamp 2026-08-06 15:30:00, Store s02 Z-reports are posted only through 2026-08-05 (15 records); 2026-08-06 closing checklists remain open.
- All store operations and opening shift templates (earliest `05:30`, latest `13:00`) operate in the `America/Los_Angeles` timezone.
- Gross tenders in `pos_s02_tenders` ($5,720.53 across 595 tenders) exceed ticket gross revenue ($5,395.98 across 617 tickets) due to tips and tender adjustments.