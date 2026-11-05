# Store s06 Shift Handover Reference Note

Operational metrics and handover rules captured at simulation timestamp 2026-08-07 15:30:00 for store s06.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | Operational drawer cycle in `register_sessions`, balanced via `cash_drawer_counts` and `register_reconciliations`. |
| Z-Report | Final end-of-day register balancing report stored in `pos_s06_z_reports`; 12 completed records through 2026-08-06. |
| Shift Template | Predefined scheduling block in `shift_templates` spanning shift start windows from 05:30 to 13:00. |
| Food Safety Log | Midday sanitation check logged in `view_food_safety_log_summary_YYYY_MM_DD`. |

## 2. Shift & Register Metrics

- **Average Ticket Value** = SUM(`gross_amount`) ÷ COUNT(`ticket_id`) from `pos_s06_tickets`; store s06 base is $8.99 ($4,179.98 across 465 tickets).
- **Basket Item Density** = COUNT(`item_id`) from `pos_s06_ticket_items` ÷ COUNT(`ticket_id`) from `pos_s06_tickets`; s06 baseline is 2.15 items/ticket (999 items across 465 tickets).
- **Tender Realization** = SUM(`amount`) from `pos_s06_tenders` ÷ SUM(`gross_amount`) from `pos_s06_tickets`; s06 baseline is $4,430.68 across 447 tenders vs. $4,179.98 gross tickets.
- **Break Adherence Rate** = COUNT(`break_id`) in `break_records` ÷ COUNT(`punch_id`) in `time_punches`; network standard is 1.0 (417 breaks across 417 punches).

## 3. Register & Session Encodings

| Stored value | Meaning | Counts toward active shift |
| --- | --- | --- |
| `OPEN` | Active midday drawer session in `register_sessions`. | Yes |
| `CLOSED` | Balanced session with matching `cash_drawer_counts` (126 chain records). | No |
| `RECONCILED` | Formally posted in `register_reconciliations` (126 chain records). | No |
| `Z_FINAL` | Session finalized and batched into `pos_s06_z_reports` (12 s06 records). | No |

## 4. Reporting Caveats

- `pos_s06_z_reports` terminates on 2026-08-06 (12 rows); do not query Z-reports for 2026-08-07 midday balancing prior to EOD close.
- `view_food_safety_log_summary_2026_08_07` reports 0 rows at 15:30:00, compared to 3 rows recorded daily from 2026-08-04 through 2026-08-06.
- The 10 recorded `training_completions` posted exactly at 2026-08-07 15:00:00; flag to avoid skewing midday labor floor hours.
- Store s06 cumulative figures from 2026-08-01 through 2026-08-07 15:30:00 reflect 465 tickets, 999 item lines, and 447 tender payments.