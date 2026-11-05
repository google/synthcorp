# Store s06 Shift Handover Reference

Simulation state as of 2026-08-05 15:30:00 (America/Los_Angeles). Operational handover baseline for store s06 covering historical audit logs (2026-08-01 to 2026-08-04) and open midday sessions.

## Terminology

| Term | Definition |
| --- | --- |
| Register Session | POS till window tracked in `register_sessions`; balances against `cash_drawer_counts`. |
| Z-Report | End-of-day register settlement record logged in `pos_s06_z_reports`. |
| Tender Balancing | Audit reconciliation matching `pos_s06_tenders` collections to `pos_s06_tickets`. |
| Shift Template | Standardized shift configuration spanning opening (`05:30`) to afternoon (`13:00`) starts. |

## Metric Formulas and Thresholds

- **Average Ticket Amount** = SUM(`pos_s06_tickets.amount`) ÷ COUNT(`pos_s06_tickets.id`); historical baseline is $8.95 per ticket ($2,926.69 gross across 327 records).
- **Item Attach Rate** = COUNT(`pos_s06_ticket_items.id`) ÷ COUNT(`pos_s06_tickets.id`); baseline is 2.15 items per ticket (703 lines totaling $3,030.75 across 327 tickets).
- **Tender Collection Variance** = SUM(`pos_s06_tenders.amount`) - SUM(`pos_s06_tickets.amount`); historical tenders total $3,106.89 across 313 rows ($9.93 average tender).
- **Daily Z-Report Cadence** = COUNT(`pos_s06_z_reports.id`) ÷ operational days; target is 2 reports per day (8 closed reports recorded across 4 days, 2026-08-01 to 2026-08-04).

## Reporting Caveats

- `pos_s06_z_reports` cover 2026-08-01 through 2026-08-04 (8 rows); midday sessions for 2026-08-05 remain unfinalized at timestamp 15:30:00 PST.
- Enterprise POS sync monitors report 2 unresolved errors (`pos_sync_errors` = 2 rows) across the network.
- Historical void counts (`receipt_voids` = 75 rows enterprise-wide, `pos_voids_raw` = 55 rows) must not be subtracted directly from tender settlement totals.
- Store hours and staffing punches operate under `America/Los_Angeles` local time; midnight batching runs cut off at 23:59:59 PST.