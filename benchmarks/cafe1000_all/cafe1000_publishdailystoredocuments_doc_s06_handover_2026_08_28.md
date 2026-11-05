# Store s06 Shift Handover Reference Note

Operational snapshot and midday handover rules for Store s06 as of 2026-08-28 15:30:00 (timezone: `America/Los_Angeles`).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | Active POS terminal operating window in `register_sessions`; reconciles against `cash_drawer_counts`. |
| Z-Report | Final end-of-day register closing report stored in `pos_z_reports` / `pos_s06_z_reports`. |
| Shift Assignment | Scheduled work allocation in `shift_assignments` matching shift templates (05:30 to 13:00). |
| Cash Variance | Discrepancy between counted drawer cash and logged POS cash tenders in `int_cash_variances`. |

## 2. Bespoke Metric Formulas & Thresholds

- **Store s06 Average Ticket Amount** = SUM(`pos_s06_tickets.gross_revenue`) ÷ COUNT(`pos_s06_tickets.ticket_id`). Store s06 historical average is $11.83 ($26,491.22 across 2,240 tickets).
- **Item Price Average** = SUM(`pos_s06_ticket_items.amount`) ÷ COUNT(`pos_s06_ticket_items.item_id`). Store s06 baseline is $4.55 ($27,264.55 across 5,989 line items).
- **Tender Realization Rate** = SUM(`pos_s06_tenders.tender_amount`) ÷ COUNT(`pos_s06_tenders.tender_id`). Store s06 averages $13.03 ($28,228.43 across 2,166 tender records).
- **Drawer Discrepancy Flag** = System variance alert triggered when `cash_variance` ≠ $0.00 in `int_cash_variances` (network-wide tracked variance: -$32.00 across 360 records).

## 3. Register & Entity Encodings

| Stored Value | Meaning | Counts Toward Daily Sales |
| --- | --- | --- |
| `pos_s06_tickets` | Standard POS transactions for Store s06 (2,240 total rows through 2026-08-27). | Yes |
| `pos_s06_z_reports` | Approved register closing summaries (54 reports for s06). | No (Summary only) |
| `void_count_2026_08_28` | Pre-handover line/ticket cancellations logged at register (1 count on 2026-08-28). | No |
| `member_zrel_count_2026_08_28` | Loyalty zero-balance release/settlement flag (1 entry on 2026-08-28). | No |

## 4. Reporting Caveats

- Store s06 local register raw exports (`pos_s06_tickets`, `pos_s06_ticket_items`, `pos_s06_tenders`, `pos_s06_z_reports`) cover 2026-08-01 through 2026-08-27; intraday transactions for 2026-08-28 reside in active views (`view_daily_sales_flash_summary_2026_08_28`).
- Midday shift templates originate between 05:30 and 13:00; time clock punches must be verified via `sched_time_clock` (1,634 rows) against `time_punches`.
- Food safety log summaries for 2026-08-28 show 2 recorded inspections in `view_food_safety_log_summary_2026_08_28`.
- Network-wide registers comprise 24 physical units across 26 store leases; Store s06 terminal configurations map to `pos_terminal_configs`.