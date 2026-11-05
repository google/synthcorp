# Store s04 Opening and Closing Checklist Reference

Operational checklist covering opening preparation, register settlement reconciliation, and sanitation routines for store s04.

## Terminology

| Term | Definition |
| --- | --- |
| Opening Checklist | Opening routines executed prior to the 05:30 shift template start, covering equipment readiness and opening cash drawer counts. |
| Z-Report | Final end-of-day register settlement (`pos_s04_z_reports`) generating balancing totals for drawer reconciliation. |
| Cash Variance | Discrepancy between counted drawer cash and calculated drawer balance in `int_cash_variances`. |
| Sanitation Check | Food safety and station hygiene verification logged in `sanitation_checks`. |

## Settlement and Operational Metrics

- **Register Ticket Average** = SUM(`pos_s04_tickets.total_amount`) ÷ COUNT(`pos_s04_tickets.ticket_id`). Store s04 benchmark is $10.53 ($12,497.67 across 1,187 tickets).
- **Average Tender Amount** = SUM(`pos_s04_tenders.tender_amount`) ÷ COUNT(`pos_s04_tenders.tender_id`). Store s04 benchmark is $11.70 ($13,205.09 across 1,129 tenders).
- **Basket Item Density** = COUNT(`pos_s04_ticket_items.item_id`) ÷ COUNT(`pos_s04_tickets.ticket_id`). Store s04 benchmark is 2.43 items per ticket (2,879 items at $4.47 average).
- **Network Cash Variance** = SUM(`int_cash_variances.variance_amount`) ÷ COUNT(`int_cash_variances.variance_id`). Mean variance is $-0.12 ($-15.00 total across 126 records).

## Reporting Caveats

- Table `store_tasks` and `store_task_completions` contain 0 rows; opening/closing verification queries must directly evaluate `sanitation_checks` (240 rows chain-wide) and `pos_s04_z_reports` (28 rows).
- Store s04 Z-reports cover 2026-08-01 through 2026-08-14 with 28 completed records, representing exactly 2 settlement runs per operational day.
- Shift assignments reference templates starting at 05:30 and closing at 13:00 (America/Los_Angeles); time punches outside this range map to scheduled opening/closing buffers.
- Equipment checks are audited via `temperature_readings` (960 rows chain-wide) and `grinder_calibrations` (242 rows) rather than task template logs.