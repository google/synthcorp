# Store s08 Opening and Closing Checklist Reference

Operational baseline for Store s08 checklists covering opening procedures, register settlement verification, and sanitation routines through simulation timestamp 2026-08-19 15:30:00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Z-Report | Final end-of-day register settlement reading; Store s08 logged 36 reports across 2026-08-01 to 2026-08-18 (`pos_s08_z_reports`). |
| Dial-in Calibration | Morning grinder burr adjustment check logged in `grinder_calibrations` prior to service. |
| Drawer Reconciliation | Matching POS tender totals against counted physical cash in `register_reconciliations` and `cash_drawer_counts`. |
| Sanitation Check | Food-contact surface cleaning, line wipe-down, and chemical sanitization logged in `sanitation_checks`. |

## 2. Bespoke Formulas and Thresholds

- **Cash Drawer Variance** = `cash_drawer_counts.counted_amount` − `register_reconciliations.expected_amount`; threshold is $0.00 (system net variance is $-23.00 across 198 records in `int_cash_variances`).
- **Store s08 Tender-to-Ticket Ratio** = `COUNT(pos_s08_tenders.tender_id)` ÷ `COUNT(pos_s08_tickets.ticket_id)`; 1,566 tenders against 1,619 tickets ($18,262.80 vs. $17,098.27 gross revenue).
- **Grinder Calibration Band** = Target setting must fall within 15.0 to 38.0 as recorded in `grinder_calibrations`.
- **Opening Shift Window** = Opening checklists execute during morning shift assignments starting at 05:30 based on `shift_templates`.

## 3. Status Encodings

| Stored value | Meaning | Counts toward settlement |
| --- | --- | --- |
| `ZREL` | Reconciled register batch verified in audit view | Yes |
| `CLOSED` | Terminal shift closed and drawer reconciled | Yes |
| `VOID` | Voided transaction item (`receipt_voids`, 286 rows) | No |
| `REFUND` | Customer refund reversal (`refunds`, 32 rows) | No |

## 4. Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 rows; task verification queries must join operational tables directly (`sanitation_checks` with 304 rows, `temperature_readings` with 1,217 rows, `pos_s08_z_reports`).
- Store s08 daily POS reporting covers exactly 36 Z-reports (2 per day across active terminals) spanning 2026-08-01 to 2026-08-18.
- Tender collections in `pos_s08_tenders` ($18,262.80) exceed ticket totals ($17,098.27) due to tip line items and multi-tender splits.
- Network register tables (`register_sessions`, `cash_drawer_counts`, `register_reconciliations`) contain 342 records through 2026-08-19; Store s08 accounts for 36 closed sessions.