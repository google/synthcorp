# Store s08 Shift Handover Reference

## Terminology

| Term | Definition |
| --- | --- |
| `pos_s08_tickets` | Individual store transactions; 254 completed tickets totaling $2,374.59. |
| `pos_s08_ticket_items` | Granular register line items sold; 575 rows totaling $2,446.75. |
| `pos_s08_tenders` | Register settlement payment records; 245 rows totaling $2,501.30. |
| `pos_s08_z_reports` | Terminal daily closeout summaries; 6 records across 2026-08-01 to 2026-08-03. |
| `register_sessions` | Terminal work sessions; 72 records network-wide across 18 registers. |

## Handover Metrics & Operational Formulas

- **Average Ticket Amount** = SUM(`pos_s08_tickets.gross_amount`) ÷ COUNT(`pos_s08_tickets.ticket_id`); baseline is $9.35 over 254 tickets.
- **Average Item Price** = SUM(`pos_s08_ticket_items.amount`) ÷ COUNT(`pos_s08_ticket_items.item_id`); baseline is $4.26 over 575 items.
- **Average Tender Amount** = SUM(`pos_s08_tenders.amount`) ÷ COUNT(`pos_s08_tenders.tender_id`); baseline is $10.21 over 245 tenders.
- **Basket Item Density** = COUNT(`pos_s08_ticket_items.item_id`) ÷ COUNT(`pos_s08_tickets.ticket_id`); Store s08 operates at 2.26 items per ticket.

## Staffing & Coverage Limits

- Store timezone operates under `America/Los_Angeles`.
- Earliest shift template begins at 05:30; midday handover interval executes against the 13:00 template threshold.
- Staff coverage reflects 181 `sched_time_clock` entries and 181 `sched_breaks` entries, backed by 240 `time_punches` and 240 `break_records`.

## Reporting Caveats

- Z-reports for Store s08 (`pos_s08_z_reports`) cover 2026-08-01 through 2026-08-03; at simulation timestamp 2026-08-04 15:30:00, midday trade has not generated a closeout report.
- Midday food safety checks on 2026-08-04 log 3 entries in `view_food_safety_log_summary_2026_08_04`, compared to 1 entry on 2026-08-02 and 1 on 2026-08-03.
- Tender count (245 rows) does not match ticket volume (254 rows); tender dollars exceed ticket gross by $126.71 ($2,501.30 tender vs. $2,374.59 ticket).
- Cash balances are tracked via `cash_drawer_counts` (72 rows) and `register_reconciliations` (72 rows) across the 2026-08-01 to 2026-08-04 reporting window.