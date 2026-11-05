# Store s05 Checklist & Reconciliation Reference

Operational audit reference for Store s05 opening checklists, POS register settlement verification, and sanitation logs through 2026-08-26 15:30:00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Z-Report | Final end-of-day register closure report stored in `pos_s05_z_reports` / `pos_z_reports`. |
| Settlement Session | Terminal cashier balance event recorded in `register_sessions` and balanced against `card_settlements`. |
| Sanitation Check | Daily routine audit record in `sanitation_checks` covering facility and food safety hygiene. |
| Drawer Reconciliation | Variance calculation linking `cash_drawer_counts` to `register_reconciliations`. |

## 2. Metric Formulas and Thresholds

- **POS Ticket Average (s05)** = SUM(`gross_amount`) ÷ COUNT(`ticket_id`) from `pos_s05_tickets`; evaluates to $11.59 across 2,146 tickets ($24,865.93 gross).
- **Tender Variance (s05)** = SUM(`pos_s05_tenders.amount`) − SUM(`pos_s05_tickets.amount`); s05 tenders total $26,414.70 across 2,077 records vs. $24,865.93 across 2,146 tickets.
- **Drawer Reconciliation Variance** = `actual_cash` − `expected_cash` in `register_reconciliations`; network cash variance tracks at $-38.00 across 324 records in `int_cash_variances`.
- **Shift Template Open/Close Window** = Earliest opening shift begins at 05:30; closing shift ends at 13:00 per `shift_templates`.

## 3. Register & Reconciliation Encodings

| Stored Value | Meaning | Counts Toward Daily Close |
| --- | --- | --- |
| `pos_s05_z_reports` | Official s05 register settlement (50 records, 2026-08-01 to 2026-08-25) | Yes |
| `register_sessions` | System-wide POS terminal session logs (474 rows) | Yes |
| `sanitation_checks` | Facility sanitation routine completions (416 rows network-wide) | Yes |
| `store_tasks` | Operational task checklist tracking (0 rows populated) | No |

## 4. Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 rows; task auditing relies directly on `sanitation_checks` (416 rows) and `pos_s05_z_reports` (50 rows).
- POS export tables for s05 run from 2026-08-01 through 2026-08-25; records for 2026-08-26 remain pending settlement batches.
- Timecard synchronization in `stg_sched_time_clock` contains 1,110 rows, covering scheduled open/close shifts against 1,577 records in `shift_assignments`.