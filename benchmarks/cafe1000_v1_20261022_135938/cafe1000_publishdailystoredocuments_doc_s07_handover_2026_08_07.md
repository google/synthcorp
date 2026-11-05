# Store s07 Shift Handover Reference Note

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | POS terminal operational window in `register_sessions`; opens at shift start, closes at handover. |
| Z-Report | Final end-of-day register balancing report stored in `pos_s07_z_reports`. |
| Drawer Reconciliation | Physical cash count comparison recorded in `cash_drawer_counts` and `register_reconciliations`. |
| Midday Handover | Operational shift change evaluated at 2026-08-07 15:30:00 between morning and evening crews. |

## 2. Metrics

- **Average Ticket Amount** = SUM(`pos_s07_tickets.amount`) ÷ COUNT(`ticket_id`). Store s07 baseline is $9.03 ($4,577.00 gross across 507 tickets).
- **Item Attach Rate** = COUNT(`pos_s07_ticket_items.item_id`) ÷ COUNT(`pos_s07_tickets.ticket_id`). Store s07 baseline is 2.16 (1,093 items across 507 tickets).
- **Tender-to-Sale Differential** = SUM(`pos_s07_tenders.amount`) − SUM(`pos_s07_tickets.amount`). Store s07 records $4,925.26 across 491 tender lines versus $4,577.00 ticket gross.
- **Coverage Punch Ratio** = COUNT(`time_punches.punch_id`) ÷ COUNT(`shift_assignments.assignment_id`). Requires 1.00; network benchmark is 417 punches across 417 assignments.

## 3. Register & Session Encodings

| Stored value | Meaning | Counts toward handover |
| --- | --- | --- |
| `OPEN` | Session currently processing transactions on register. | Yes (in-progress) |
| `CLOSED` | Session shut down pending cash drawer reconciliation. | Yes |
| `RECONCILED` | Drawer counted and matched in `register_reconciliations`. | Yes |
| `SYNC_ERROR` | Terminal failure logged in `pos_sync_errors` (2 system rows). | No |

## 4. Reporting Caveats

- `pos_s07_z_reports` contains 12 closed reports through 2026-08-06; 2026-08-07 sessions remain open until closing settlement.
- `pos_s07_tickets` contains 507 records through 2026-08-06; 2026-08-07 midday sales reside in active `register_sessions` and raw staging batches.
- `view_food_safety_log_summary_2026_08_07` contains 0 rows at 15:30:00; temperature checks must be reconciled before the evening shift starts.
- Ten `training_completions` posted at 2026-08-07 15:00:00; employees completing training during morning shifts require manual labor punch verification.