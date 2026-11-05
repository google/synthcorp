# Store s02 Shift Handover Reference

Operational context: Store s02 handover snapshot at 2026-08-10 15:30:00 America/Los_Angeles, covering midday transition, register reconciliation, and staffing coverage.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | Active terminal operating window in `register_sessions` tied to `pos_terminal_configs`. |
| Cash Drawer Count | Physical cash audit logged in `cash_drawer_counts` during shift exchange. |
| Shift Handover | Midday personnel transition at 13:00 mapped to `shift_templates` (05:30–13:00 window). |
| Z-Report | Final end-of-day register closure record stored in `pos_s02_z_reports`. |

## 2. Bespoke Formulas & Thresholds

- **Cash Variance** = `cash_drawer_counts.actual_amount` − `register_reconciliations.expected_amount`. Acceptable per-session threshold is $0.00; network aggregate variance logged across 36 `int_cash_variances` records is -$3.00 (average -$0.08).
- **Average Ticket (Store s02)** = SUM(`pos_s02_tickets.total_amount`) ÷ COUNT(`pos_s02_tickets.ticket_id`). Baseline across 1,129 tickets is $9.50 ($10,724.75 gross).
- **Item Attach Rate** = COUNT(`pos_s02_ticket_items.item_id`) ÷ COUNT(`pos_s02_tickets.ticket_id`). Store s02 midday benchmark is 2.24 items per ticket (2,527 items).
- **Labor Shift Adherence** = COUNT(`time_punches.punch_id`) ÷ COUNT(`shift_assignments.assignment_id`) for scheduled shifts between 05:30 and 13:00.

## 3. Register & Session Encodings

| Stored value | Meaning | Counts in Cash Recon |
| --- | --- | --- |
| `OPEN` | Active register session accepting orders in `register_sessions`. | No |
| `CLOSED` | Shift ended; physical audit entered in `cash_drawer_counts`. | Yes |
| `RECONCILED` | Terminal balanced against `register_reconciliations` (180 total across network). | Yes |

## 4. Reporting Caveats

- Midday 2026-08-10 reporting relies on interim `register_sessions` and `time_punches`; the 27 historical `pos_s02_z_reports` cover only closed days through 2026-08-09.
- Cumulative Store s02 tenders in `pos_s02_tenders` ($11,329.02 across 1,081 records) exceed gross ticket sales ($10,724.75) due to split payments and tip receipts.
- Food safety verification on 2026-08-10 includes 1 health inspection logged at 10:00:00 (`health_inspections`) and 4 entries in `view_food_safety_log_summary_2026_08_10`.
- Staff scheduling evaluations must filter `sched_shifts` between 05:30 opening and 13:00 midday handover cutoffs.