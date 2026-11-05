# Store s02 Operations Review - Week Ending 2026-08-07 18:00:00

## Terminology

| Term | Definition |
| --- | --- |
| Register Ticket | Single POS sale record logged in `pos_s02_tickets`. |
| Tender Settlement | Payment capture line in `pos_s02_tenders`. |
| Z-Report | Register end-of-day balancing report logged in `pos_s02_z_reports`. |
| Ticket Item | Individual line item sold logged in `pos_s02_ticket_items`. |

## Metric Formulas and Thresholds

- **Daily Throughput** = COUNT(`pos_s02_tickets.ticket_id`) per business day; week volume totaled 745 tickets at an average ticket amount of $8.69.
- **Item Velocity** = COUNT(`pos_s02_ticket_items.item_id`) ÷ COUNT(`pos_s02_tickets.ticket_id`); week ratio is 1,554 items across 745 tickets (2.09 items/ticket, $4.30 average item revenue).
- **Tender Variance** = SUM(`pos_s02_tenders.amount`) − SUM(`pos_s02_tickets.amount`); actual delta is $6,858.63 tenders (715 rows) minus $6,471.99 ticket gross ($386.64 difference).
- **Network Revenue Contribution** = Store s02 ticket gross ($6,471.99) ÷ network net sales ($47,685.81 across 5,137 receipts); store s02 accounts for 13.57% of network net sales.

## Reporting Caveats

- `pos_s02_z_reports` contains 18 records spanning 2026-08-01 through 2026-08-06; 2026-08-07 Z-reports are ungenerated as the simulation cutoff is 2026-08-07 17:00:00 prior to the 18:00:00 review time.
- Tender settlements (`pos_s02_tenders`, 715 rows) do not equal ticket count (`pos_s02_tickets`, 745 rows), indicating 30 transactions pending register session settlement.
- Network summary table values ($47,685.81 net sales, $4,056.15 tax collected, 5,137 receipts) represent all chain operations and must not be queried as store s02 totals.
- Guest feedback metrics rely on 48 rows in `survey_responses` and 126 rows in `zd_satisfaction_ratings`; store attribution requires joining via receipt transaction identifiers.