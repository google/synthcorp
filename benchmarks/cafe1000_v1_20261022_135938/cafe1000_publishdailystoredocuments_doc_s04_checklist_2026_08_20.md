# Store s04 Opening and Closing Checklist Reference

Operational rules for Store s04 checklist completion, register settlement, and sanitation verification covering 2026-08-01 through 2026-08-19.

## Terminology

| Term | Definition |
| --- | --- |
| Z-Report | Final terminal settlement record stored in `pos_s04_z_reports` (38 runs total). |
| Cash Drawer Count | Cash audit captured in `cash_drawer_counts` and matched against `register_reconciliations`. |
| Sanitation Check | Food safety and area cleaning logged in `sanitation_checks` (320 system records). |
| Shift Template | Scheduled operating coverage starting at 05:30 opening through 13:00 midday handoff. |

## Metrics & Thresholds

- **Cash Variance** = `actual_cash` − `expected_cash` from `int_cash_variances`; Store s04 flags variance when absolute value exceeds $0.00 (chain average -$0.12 across 216 records).
- **Grinder Calibration Range** = Setting value from `grinder_calibrations`; must remain within 15.0 to 38.0 during opening routine.
- **Store s04 Average Ticket** = SUM(`total_amount`) ÷ COUNT(`ticket_id`) from `pos_s04_tickets`; baseline is $10.84 across 1,580 tickets ($17,127.67 gross revenue).
- **Tender Settlement Variance** = SUM(`pos_s04_tenders.amount`) − SUM(`pos_s04_tickets.amount`); baseline variance is $970.83 ($18,098.50 tenders across 1,511 records vs $17,127.67 tickets).

## Status Encodings

| Stored value | Meaning | Counts toward settlement |
| --- | --- | --- |
| `CLOSED` | Completed register session in `register_sessions` (360 total across stores). | Yes |
| `RECONCILED` | Balanced drawer count matching register totals in `register_reconciliations`. | Yes |
| `PASSED` | Verified daily equipment and hygiene run in `sanitation_checks`. | Yes |
| `VARIANCE` | Drawer count mismatch logged in `int_cash_variances`. | No |

## Reporting Caveats

- `store_tasks` and `store_task_completions` currently contain 0 rows; checklist audit queries must join `pos_s04_z_reports`, `sanitation_checks`, and `register_sessions`.
- Store s04 records run 2026-08-01 to 2026-08-19; 2026-08-20 closing checklists remain open until evening batch sync.
- Opening procedures must commence at 05:30 per `shift_templates`; earlier punches indicate unscheduled maintenance.
- `pos_s04_tenders` ($18,098.50) exceeds `pos_s04_tickets` ($17,127.67) due to tip adjustments and tender over-tendering.