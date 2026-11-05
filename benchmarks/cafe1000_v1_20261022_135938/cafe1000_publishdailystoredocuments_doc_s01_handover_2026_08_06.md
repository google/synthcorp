# Store s01 Shift Handover Reference

## Terminology

| Term | Definition |
| --- | --- |
| Register Session | Active POS operating drawer session recorded in `register_sessions`. |
| Z-Report | Final closing terminal reconciliation record stored in `pos_s01_z_reports`. |
| Handover Window | Operational shift boundary running from opening (05:30) to midday handover (13:00) per `shift_templates`. |
| Tender Discrepancy | Variance between `pos_s01_tenders` collected amounts and `pos_s01_tickets` sale totals. |

## Bespoke Metrics

- **Average Ticket Value** = SUM(`pos_s01_tickets.amount`) ÷ COUNT(`pos_s01_tickets.ticket_id`). Store s01 baseline is $9.36 across 645 tickets ($6,037.62 total).
- **Average Item Price** = SUM(`pos_s01_ticket_items.amount`) ÷ COUNT(`pos_s01_ticket_items.item_id`). Store s01 baseline is $4.32 across 1,434 ticket items ($6,200.75 total).
- **Average Tender Amount** = SUM(`pos_s01_tenders.amount`) ÷ COUNT(`pos_s01_tenders.tender_id`). Store s01 baseline is $10.29 across 624 tender records ($6,422.80 total).
- **Coverage Punch Completion Rate** = COUNT(`time_punches.punch_id`) ÷ COUNT(`shift_assignments.assignment_id`). Network baseline is 1.0 (360 punches across 360 shift assignments).

## Reporting Caveats

- `pos_s01_z_reports` contains 15 records covering 2026-08-01 through 2026-08-05; midday handover data at 2026-08-06 15:30:00 remains open in `register_sessions` and raw ticket tables.
- Total tender gross ($6,422.80 across 624 records) exceeds ticket sales ($6,037.62 across 645 tickets) due to tip adjustments and multi-tender splits.
- POS terminal logs show 2 entries in `pos_sync_errors`; verify pending sync rows before finalizing drawer cash counts in `cash_drawer_counts`.
- Time tracking in `sched_time_clock` totals 294 rows, whereas core HR tables report 360 rows in `time_punches` and 360 rows in `break_records`; join by employee ID rather than external schedule key.