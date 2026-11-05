# Store s01 Opening and Closing Checklist Reference

Operational checklist reference for Store s01 across opening procedures, terminal settlements, and sanitation logs for the window 2026-08-01 through 2026-08-12 (America/Los_Angeles).

## Terminology

| Term | Definition |
| --- | --- |
| Z-Report | Final end-of-day register closeout report in `pos_s01_z_reports` (33 total records). |
| Register Session | Terminal shift activation stored in `register_sessions` (216 chain records). |
| Cash Reconciliation | Balance verification between `cash_drawer_counts` and `register_reconciliations`. |
| Sanitation Check | Food safety and cleaning audit logs recorded in `sanitation_checks` (192 chain records). |

## Metric Formulas and Thresholds

- **Register Cash Variance** = SUM(`cash_drawer_counts.amount`) − SUM(`register_reconciliations.expected_amount`); net variance benchmark is `$-19.00` across 72 records in `int_cash_variances`.
- **Dial-in Grind Calibration** = Evaluated range is `16.0` to `38.0` according to `grinder_calibrations`.
- **Store s01 Ticket Average** = SUM(`pos_s01_tickets.gross_amount`) ÷ COUNT(`pos_s01_tickets.ticket_id`); Store s01 settled 1,444 tickets totaling `$14,730.84` ($10.20 average ticket).
- **Tender Realization Rate** = SUM(`pos_s01_tenders.amount`) ÷ SUM(`pos_s01_tickets.gross_amount`); Store s01 collected `$15,730.92` across 1,400 tenders against `$14,730.84` in ticket charges.

## Status Encodings and Operational Windows

| Stored value | Meaning | Active in verification |
| --- | --- | --- |
| `05:30` | Earliest opening shift template time (`shift_templates`). | Yes |
| `13:00` | Latest shift template start boundary (`shift_templates`). | Yes |
| `America/Los_Angeles` | Store operational timezone configured in `stores` and `sched_locations`. | Yes |
| `pos_sync_errors` | POS unmerged sync failure state (5 rows recorded). | No |

## Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 rows; opening/closing completion relies on proxy events in `sanitation_checks` and `register_reconciliations`.
- `pos_s01_z_reports` covers 2026-08-01 through 2026-08-11; settlement verification for 2026-08-12 is pending at simulation timestamp `2026-08-12 15:30:00`.
- Five unmapped terminal errors in `pos_sync_errors` account for the delta between Store s01 ticket volume (1,444) and tender records (1,400).
- Water filtration checklist routines are not daily: all 16 system records in `water_filter_changes` executed strictly on `2026-08-07`.