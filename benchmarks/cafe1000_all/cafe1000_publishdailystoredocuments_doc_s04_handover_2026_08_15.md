# Store s04 Shift Handover & Register Operational Reference

Handover standards for store s04 register sessions, staffing coverage, and drawer reconciliations as of simulation timestamp 2026-08-15 15:30:00.

## Terminology

| Term | Definition |
| --- | --- |
| Register Session | Active drawer assignment in `register_sessions` tied to a terminal configuration and cashier. |
| Z-Report | Final end-of-day register closure record stored in `pos_s04_z_reports`. |
| Midday Handover | Shift transition occurring at 13:00 between morning template (05:30) and closing staff. |
| Cash Variance | Difference between counted physical cash and expected drawer totals in `register_reconciliations`. |

## Bespoke Metrics & Thresholds

- **Average Ticket Value** = SUM(`pos_s04_tickets.total_amount`) ÷ COUNT(`pos_s04_tickets.ticket_id`). Store s04 historical baseline is $10.53 (1,187 tickets totaling $12,497.67).
- **Item Attach Rate** = COUNT(`pos_s04_ticket_items.item_id`) ÷ COUNT(`pos_s04_tickets.ticket_id`). Store s04 benchmark is 2.43 items/ticket (2,879 ticket items across 1,187 tickets).
- **Tender Over-Collection Margin** = SUM(`pos_s04_tenders.amount`) − SUM(`pos_s04_tickets.total_amount`). Store s04 baseline is +$707.42 ($13,205.09 tenders across 1,129 records vs $12,497.67 ticket gross).
- **Drawer Discrepancy Threshold** = `cash_drawer_counts.counted_amount` − `register_reconciliations.expected_amount`. System alerts trigger if absolute variance > $0.00 (enterprise cash variance pool tracks -$15.00 across 126 logged events).

## Status Encodings

| Stored value | Meaning | Included in Shift Recon |
| --- | --- | --- |
| `OPEN` | Active register session currently processing store transactions. | No |
| `RECONCILED` | Session balanced against `cash_drawer_counts` and closed. | Yes |
| `SUSPENDED` | Session temporarily frozen during midday break coverage. | No |
| `CLOSED` | Terminal audited, locked, and posted to `pos_s04_z_reports`. | Yes |

## Reporting Caveats

- `pos_s04_z_reports` contains exactly 28 closure records from 2026-08-01 through 2026-08-14; in-flight sessions for 2026-08-15 midday do not post until evening store closure.
- Labor hours are governed by 9 shift templates (spanning 05:30 to 13:00); all 905 time punches and 905 break records must match scheduled assignments.
- Tender counts in `pos_s04_tenders` (1,129 rows) do not match raw ticket counts (1,187 rows) due to split tenders and non-tendered transactions.