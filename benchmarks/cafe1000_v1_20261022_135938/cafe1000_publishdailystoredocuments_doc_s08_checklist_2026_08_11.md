# Store s08 Operational Checklist Reference

## Terminology

| Term | Definition |
| --- | --- |
| Opening Checklist | Morning routine starting at `05:30` per `shift_templates`, covering equipment checks and opening cash drawer counts. |
| Z-Report | Daily closing register settlement batch from `pos_s08_z_reports` (20 rows, 2026-08-01 to 2026-08-10). |
| Register Reconciliation | Drawer-to-terminal balancing logged in `register_reconciliations` (198 chain records, 2026-08-01 to 2026-08-11). |
| Sanitation Check | Food safety and sanitation log entries in `sanitation_checks` (176 chain records, 2026-08-01 to 2026-08-11). |

## Bespoke Metric Formulas and Thresholds

- **Store s08 Register Settlement Balance** = SUM(`tender_amount`) from `pos_s08_tenders` ($9,180.97 across 850 rows) minus SUM(`total_amount`) from `pos_s08_tickets` ($8,591.49 across 878 rows).
- **Z-Report Settlement Cadence** = COUNT(`pos_s08_z_reports`) ÷ operating days; Store s08 logged 20 settlement reports over 10 days (2026-08-01 to 2026-08-10), exactly 2 reports per day.
- **Grinder Calibration Range** = Dial-in reading from `grinder_calibrations`; must verify within stored bounds of `16.0` to `38.0` (178 records logged).
- **Network Cash Variance Exposure** = SUM(`variance_amount`) from `int_cash_variances`; network baseline is $-20.00 across 54 rows (average $-0.37 per event).

## Reporting Caveats

- `pos_s08_z_reports` ends on 2026-08-10, whereas `register_sessions` and `cash_drawer_counts` include data through 2026-08-11.
- All store operational timestamps evaluate against `America/Los_Angeles` per `dim_store` and `sched_locations`.
- Exactly 3 records exist in `pos_sync_errors`; uncommitted POS records must be audited when tender and ticket totals diverge.
- `store_tasks` and `store_task_completions` contain 0 rows; task verification relies directly on `sanitation_checks`, `cash_drawer_counts`, and `pos_s08_z_reports`.