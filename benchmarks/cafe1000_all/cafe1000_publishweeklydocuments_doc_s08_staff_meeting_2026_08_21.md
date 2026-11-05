# Store s08 Staff Meeting Minutes - Week Ending 2026-08-21 18:00:00

Store s08 weekly review covering barista shift allocations, register balancing, and guest survey collection across operating dates 2026-08-01 through 2026-08-21.

## Terminology

| Term | Definition |
| --- | --- |
| Shift Allocation | Scheduled barista duty window mapped from `shift_templates` to `shift_assignments`. |
| Z-Report Reconciliation | Final register balancing session balancing `cash_drawer_counts` against `pos_s08_z_reports`. |
| Cash Variance | Discrepancy between counted drawer cash and logged POS totals tracked in `int_cash_variances`. |
| Guest Survey Response | Customer feedback submission recorded in `survey_responses` linked to `customer_surveys`. |

## Bespoke Metrics

- **Store s08 Ticket Average**: SUM(`pos_s08_tickets.gross_amount`) ÷ COUNT(`pos_s08_tickets.ticket_id`) = $10.76 across 1,823 tickets ($19,621.89 gross volume).
- **Store s08 Line Item Average**: SUM(`pos_s08_ticket_items.amount`) ÷ COUNT(`pos_s08_ticket_items.item_id`) = $4.50 across 4,487 items ($20,213.85 gross volume).
- **Tender Ticket Value**: SUM(`pos_s08_tenders.amount`) ÷ COUNT(`pos_s08_tenders.tender_id`) = $11.87 across 1,763 tender events ($20,924.98 gross volume).
- **Cash Drawer Variance Average**: SUM(`int_cash_variances.variance_amount`) ÷ COUNT(`int_cash_variances.entry_id`) = $-0.08 across 234 recorded entries ($-18.00 net variance).

## Shift and Reconciliation Encodings

| Stored Value | Meaning | Counts Toward Shift / Balance |
| --- | --- | --- |
| `05:30` | Morning opening barista shift start | Yes |
| `13:00` | Afternoon shift handover / closing band | Yes |
| `pos_s08_z_reports` | Verified end-of-day register reconciliation (40 total rows) | Yes |
| `customer_surveys` | Customer satisfaction intake header (24 store survey batches) | Yes |

## Reporting Caveats

- Store s08 z-reports cover 40 reconciliations from 2026-08-01 through 2026-08-20; counts for 2026-08-21 finalize after the 18:00:00 meeting cut-off.
- Guest feedback metrics derive from 144 `survey_responses` associated with 24 `customer_surveys` logged between 2026-08-07 and 2026-08-21.
- Total tender entries (1,763) diverge from completed ticket volume (1,823) due to split-tender aggregations and non-tendered customer logs.
- Roster templates are constrained to 9 standardized records spanning earliest template start `05:30` to latest template start `13:00`.