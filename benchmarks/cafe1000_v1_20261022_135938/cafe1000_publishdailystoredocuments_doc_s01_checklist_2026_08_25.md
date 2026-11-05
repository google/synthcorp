# Store s01 Opening and Closing Checklist Reference

## Terminology

| Term | Definition |
| --- | --- |
| Z-Report | Final register settlement summary stored in `pos_s01_z_reports` sealing register financial totals. |
| Cash Drawer Count | Physical count record in `cash_drawer_counts` verified against register transactions. |
| Register Reconciliation | Daily variance balancing entry in `register_reconciliations`. |
| Sanitation Check | Daily operational hygiene log entered into `sanitation_checks`. |

## Metrics and Thresholds

- **Cash Variance** = `cash_drawer_counts.actual_amount` − `register_reconciliations.expected_amount`. Total network cash variance across 306 rows in `int_cash_variances` is $-29.00 (average $-0.09).
- **Z-Report Settlement Verification** = SUM(`pos_s01_tenders.amount`) matched to `pos_s01_z_reports.total_tendered`. Store s01 reflects $37,822.15 across 3,010 tender records against 72 Z-reports.
- **Sanitation Routine Execution** = COUNT(`sanitation_checks.check_id`). Network volume stands at 400 completed checks between 2026-08-01 and 2026-08-25.
- **Average Ticket Size** = `pos_s01_tickets.gross_amount` ÷ COUNT(`pos_s01_tickets.ticket_id`). Store s01 baseline ticket average is $11.45 across 3,101 tickets ($35,494.90 total).

## Status Encodings

| Stored value | Meaning | Counts toward settlement |
| --- | --- | --- |
| `RECONCILED` | Register count matches expected balance within tolerance in `register_reconciliations`. | Yes |
| `CLOSED` | Register session or shift completed via `register_sessions`. | Yes |
| `OPEN` | Active register session prior to evening drawer pull. | No |
| `ZREL` | Flagged settlement or zero-balance release entry. | No |

## Reporting Caveats

- Shift execution for Store s01 aligns with the `America/Los_Angeles` operational timezone, opening at 05:30 based on `shift_templates`.
- Task tracking tables `store_tasks`, `store_task_completions`, and `ops_mart_task_compliance` hold 0 rows; sanitation routines must be queried directly from `sanitation_checks` (400 rows).
- POS Z-reports for Store s01 (`pos_s01_z_reports`) cover 72 runs from 2026-08-01 through 2026-08-24.
- Network-wide, `cash_drawer_counts` and `register_reconciliations` each record exactly 450 verification events through simulation cutoff 2026-08-25 15:30:00.