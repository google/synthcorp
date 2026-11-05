# Store s08 Shift Handover Reference Note

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | Active terminal operating window logged in `register_sessions`, balanced in `cash_drawer_counts`. |
| Z-Report | Shift-closing register snapshot logged in `pos_s08_z_reports` and `pos_z_reports`. |
| Midday Handover | Crew and cash drawer changeover executed between opening (05:30) and afternoon (13:00) shifts at 2026-08-22 15:30:00. |
| Tender Record | Payment entry in `pos_s08_tenders` linked to completed tickets. |

## 2. Metrics & Operational Formulas

- **Average Ticket Value** = SUM(`pos_s08_tickets.total_amount`) / COUNT(`ticket_id`); baseline is $10.92 across 1,910 closed tickets ($20,866.41 total).
- **Item Attach Ratio** = COUNT(`pos_s08_ticket_items.item_id`) / COUNT(`pos_s08_tickets.ticket_id`); Store s08 baseline is 2.50 items/ticket (4,767 items totaling $21,495.05).
- **Average Tender Amount** = SUM(`pos_s08_tenders.amount`) / COUNT(`tender_id`); baseline is $12.05 across 1,849 recorded transactions ($22,275.28 total).
- **Coverage Variance** = `time_punches.punch_time` vs `shift_templates.start_time` (template range 05:30 to 13:00); punches > 15 minutes past scheduled start flag staffing coverage deficits.

## 3. Status Encodings

| Stored Value | Operational Meaning | Counts in Audited Cash |
| --- | --- | --- |
| `OPEN` | Active drawer session in `register_sessions`; trade in progress. | No |
| `CLOSED` | Terminated session awaiting physical drawer pull and count. | No |
| `RECONCILED` | Balanced against `cash_drawer_counts` and `register_reconciliations` (396 network rows). | Yes |
| `SYNC_ERROR` | Terminal communication failure logged in `pos_sync_errors` (10 network rows). | No |

## 4. Reporting Caveats

- Historical tables `pos_s08_tickets` (1,910 rows) and `pos_s08_z_reports` (42 rows) cover 2026-08-01 through 2026-08-21; midday 2026-08-22 transactions remain unbatched.
- Store s08 Z-reports average exactly 2 reports per day across the 21 closed operating days.
- Gross tenders ($22,275.28) exceed ticket sales ($20,866.41) due to split tenders and tip additions captured in `pos_s08_tenders`.
- Reconciled drawer counts (396 rows) lag total register sessions (402 rows) by 6 pending sessions across the network as of 2026-08-22 15:30:00.