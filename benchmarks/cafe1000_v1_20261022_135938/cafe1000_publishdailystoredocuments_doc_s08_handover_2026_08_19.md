# Store s08 Shift Handover Reference Note

Operational snapshot at 2026-08-19 15:30:00: Store s08 cumulative metrics include 1,619 tickets ($17,098.27), 3,928 ticket items ($17,623.40), 1,566 tenders ($18,262.80), and 36 closed Z-reports covering 2026-08-01 through 2026-08-18.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Handover Session | One `register_sessions` record covering morning open (from 05:30) through midday handover (13:00–15:30). |
| Z-Report | Final register closing batch report logged in `pos_s08_z_reports` (36 rows through 2026-08-18). |
| Midday Drawer Count | Cash drawer tally stored in `cash_drawer_counts` prior to staff rotation. |
| Drawer Reconciliation | Variance record between counted drawer funds and logged payments in `register_reconciliations`. |

## 2. Metrics

- **Average Ticket Amount** = SUM(`pos_s08_tickets.amount`) ÷ COUNT(`pos_s08_tickets.ticket_id`). Store s08 baseline is $10.56 across 1,619 completed tickets.
- **Average Item Price** = SUM(`pos_s08_ticket_items.amount`) ÷ COUNT(`pos_s08_ticket_items.item_id`). Averages $4.49 across 3,928 items sold.
- **Average Tender Amount** = SUM(`pos_s08_tenders.amount`) ÷ COUNT(`pos_s08_tenders.tender_id`). Averages $11.66 across 1,566 tender events.
- **Cash Discrepancy** = ABS(`cash_drawer_counts.actual_amount` − `cash_drawer_counts.expected_amount`). Flags variance if absolute difference exceeds $0.00.

## 3. Status Encodings

| Stored Value | Meaning | Counts in Completed Totals |
| --- | --- | --- |
| `OPEN` | Active register session initiated during morning open (shift window 05:30–13:00). | No |
| `RECONCILED` | Handover count verified against shift tenders in `register_reconciliations`. | Yes |
| `Z_CLOSED` | Closed daily drawer batch recorded in `pos_s08_z_reports`. | Yes |

## 4. Reporting Caveats

- Morning shifts run 05:30–13:00; tickets created up to 2026-08-19 15:30:00 fall across the morning and opening afternoon daypart.
- `pos_s08_z_reports` contains 36 records covering 2026-08-01 through 2026-08-18; the active 2026-08-19 business day is not yet Z-closed.
- Network-wide `register_sessions`, `cash_drawer_counts`, and `register_reconciliations` maintain equal volume at 342 records across 18 registers.
- Gross tender value ($18,262.80) exceeds gross ticket revenue ($17,098.27) due to tip adjustments and over-tender cash handling across 1,566 tenders.