# Store s05 Opening and Closing Checklist: Operational Reference

Operational guidelines and settlement rules for Store s05, covering opening procedures, register settlement, and sanitation logging across the 2026-08-01 through 2026-08-28 window.

## Terminology

| Term | Definition |
| --- | --- |
| Z-Report | Final end-of-day register settlement balancing cash and tender receipts against `pos_s05_z_reports`. |
| Drawer Reconciliation | Variance check comparing counted cash in `cash_drawer_counts` against expected drawer totals in `register_reconciliations`. |
| Sanitation Check | Food safety and cleaning audit logged in `sanitation_checks` before opening and at close. |
| Register Session | Active POS shift in `register_sessions` tied to store registers and employee shifts. |

## Bespoke Metrics & Formulas

- **Store s05 Ticket Average** = SUM(`pos_s05_tickets.gross_amount`) ÷ COUNT(`pos_s05_tickets.ticket_id`). Total $27,288.69 across 2,322 tickets evaluates to $11.75 average ticket.
- **Tender Realization Rate** = SUM(`pos_s05_tenders.amount`) ÷ SUM(`pos_s05_tickets.gross_amount`). Store s05 tender volume is $28,991.36 over 2,248 records against $27,288.69 ticket gross.
- **Dial-in Wastage Variance** = Total dial-in waste tracked via `rpt_dial_in_wastage_daily` evaluated against the threshold in `rpt_shift_comp_ratio_daily`.
- **Z-Report Closure Total** = SUM(`pos_s05_z_reports.gross_amount`) across all 54 settlement events for Store s05.

## Status Encodings

| Stored Value | Meaning | Counts Toward Settlement |
| --- | --- | --- |
| `pos_s05_z_reports` | Approved end-of-day register settlement (54 runs, 2026-08-01 to 2026-08-27) | Yes |
| `pos_s05_tickets` | Completed register order records (2,322 rows, $27,288.69 total) | Yes |
| `pos_s05_tenders` | Tender settlement payments (2,248 transactions, $28,991.36 total) | Yes |
| `pos_sync_errors` | POS unsynchronized register records (13 records enterprise-wide) | No |

## Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 records; verify opening and closing task completion via `register_sessions` (510 total enterprise rows) and `pos_s05_z_reports` (54 store rows).
- Temperature and sanitation logs rely on `temperature_readings` (1,793 rows) and `sanitation_checks` (448 rows enterprise-wide, 2026-08-01 to 2026-08-28).
- Store s05 raw POS extracts (`pos_s05_tickets`, `pos_s05_z_reports`) end on 2026-08-27, while system simulation runs through 2026-08-28 15:30:00.
- Drawer variances must be audited using `int_cash_variances` (360 enterprise rows, totaling -$32.00) rather than standard POS ticket dumps.