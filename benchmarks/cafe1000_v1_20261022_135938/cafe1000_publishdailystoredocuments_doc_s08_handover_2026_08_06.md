# Store s08 Shift Handover Reference Note

Operational snapshot for store s08 as of simulation timestamp 2026-08-06 15:30:00 (America/Los_Angeles).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Handover Session | Active `register_sessions` record transferred at midday rotation (shift template interval 05:30 to 13:00). |
| Z-Report Run | POS terminal settlement recorded in `pos_s08_z_reports` summarizing closed register batches. |
| Drawer Reconcile | Physical cash audit linking `cash_drawer_counts` to `register_reconciliations`. |
| Tender Itemization | Completed payment line recorded in `pos_s08_tenders` linked to ticket items. |

## 2. Bespoke Metric Formulas and Thresholds

- **Ticket Average Gross** = SUM(`pos_s08_tickets.gross_amount`) ÷ COUNT(`pos_s08_tickets.ticket_id`). Baseline is $9.03 over 436 tickets ($3,936.38 gross revenue).
- **Line Item Yield** = SUM(`pos_s08_ticket_items.amount`) ÷ COUNT(`pos_s08_ticket_items.item_id`). Baseline is $4.29 across 949 items ($4,069.00 gross value).
- **Tender Ticket Capture** = SUM(`pos_s08_tenders.amount`) ÷ COUNT(`pos_s08_tenders.tender_id`). Yields $9.91 average across 419 tenders ($4,152.56 gross value).
- **Drawer Discrepancy Threshold** = ABS(`cash_drawer_counts.amount` − `register_reconciliations.expected_amount`). Variances exceeding $5.00 trigger manager review before handover.

## 3. Status Encodings

| Stored value | Meaning | Counts toward handover |
| --- | --- | --- |
| `OPEN` | Active register session currently taking customer orders. | Yes |
| `RECONCILED` | Terminal balanced against end-of-day Z-report. | Yes |
| `SUSPENDED` | Session temporarily paused for staff break or mid-shift cash drops. | No |
| `CLOSED` | Shift closed and drawer counted; locked until next shift template. | No |

## 4. Reporting Caveats

- `pos_s08_z_reports` contains 10 records covering 2026-08-01 through 2026-08-05; midday 2026-08-06 sessions remain unbatched at the 15:30:00 cutoff.
- Store operating timezone is fixed to `America/Los_Angeles`; morning shift templates open at 05:30 and transition at 13:00.
- POS sync health shows 2 sync errors company-wide (`pos_sync_errors`); terminal connection must be validated prior to mid-shift count submission.
- Recorded tender count (419 tenders) differs from ticket count (436 tickets) due to multi-tender transactions and open unpaid tickets.