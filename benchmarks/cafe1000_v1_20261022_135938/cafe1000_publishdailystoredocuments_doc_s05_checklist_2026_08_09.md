# Store s05 Opening and Closing Checklist Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| Opening Checklist | Morning equipment dial-in verified via `grinder_calibrations` (17.0–38.0) and `temperature_readings`. |
| Z-Report | End-of-day register balancing report logged in `pos_s05_z_reports` (16 rows, 2026-08-01 to 2026-08-08). |
| Register Settlement | Shift verification comparing `cash_drawer_counts` against `register_reconciliations` session totals. |
| Sanitation Routine | Hygiene checks recorded across `sanitation_checks` (144 chain rows, 2026-08-01 to 2026-08-09). |

## 2. Settlement and Operational Metrics

- **Register Cash Variance** = `cash_drawer_counts.amount` − `register_reconciliations.expected_amount`. Chain benchmark `int_cash_variances` records 18 entries totaling $-1.00 (average $-0.06).
- **Z-Report Tender Settlement** = SUM(`pos_s05_tenders.amount`); Store s05 reconciles $6,777.78 across 650 tenders against 16 `pos_s05_z_reports`.
- **Average Ticket Baseline** = `pos_s05_tickets.total_amount` ÷ volume; Store s05 completed 677 tickets for $6,437.01 gross revenue (average $9.51).
- **Opening Shift Window** = Shift opening template reads `shift_templates.start_time` (earliest 05:30, latest 13:00).

## 3. Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 rows; task verification queries must join operational tables (`sanitation_checks`, `grinder_calibrations`, `pos_s05_z_reports`) directly.
- `pos_s05_z_reports` ends at 2026-08-08; closing data for 2026-08-09 is unfinalized as of simulation timestamp 2026-08-09 15:30:00.
- Settled tender volume ($6,777.78 across 650 tenders) exceeds item sales ($6,628.40 across 1,526 items in `pos_s05_ticket_items`) due to tips and tax lines.
- Chain sanitation data (144 `sanitation_checks` and 576 `temperature_readings`) covers 20 stores; audit queries must filter by `store_id = 's05'`.