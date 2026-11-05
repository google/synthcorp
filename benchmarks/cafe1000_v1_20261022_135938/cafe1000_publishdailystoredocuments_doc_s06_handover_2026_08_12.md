# Store s06 Shift Handover Reference

Operational state for Store s06 as of 2026-08-12 15:30:00 America/Los_Angeles.

## Terminology

| Term | Definition |
| --- | --- |
| Register Session | Active POS checkout cycle tracked in `register_sessions` and audited by `pos_s06_z_reports`. |
| Midday Handover | Shift change following morning coverage, matching `shift_templates` spanning 05:30 to 13:00. |
| Store Tender | Payment transaction logged in `pos_s06_tenders` balancing drawer cash against tickets. |
| Drawer Reconciliation | Count recorded in `cash_drawer_counts` and settled against `register_reconciliations`. |

## Metric Formulas and Thresholds

- **Average Ticket Amount** = `pos_s06_tickets.gross_revenue` ÷ COUNT(`pos_s06_tickets.ticket_id`). Store s06 baseline is $10.04 across 915 tickets ($9,184.51 gross).
- **Item Attachment Rate** = COUNT(`pos_s06_ticket_items.item_id`) ÷ COUNT(`pos_s06_tickets.ticket_id`). Baseline is 2.33 items/ticket (2,134 items totaling $9,473.80).
- **Tender Realization Rate** = SUM(`pos_s06_tenders.amount`) ÷ SUM(`pos_s06_tickets.amount`). Store s06 tenders sum to $9,729.99 across 884 records ($11.01 average).
- **Scheduled Z-Report Count** = COUNT(`pos_s06_z_reports.report_id`). Exactly 22 reports recorded across 11 operating days (2 per day).

## Status Encodings

| Stored value | Meaning | Counts |
| --- | --- | --- |
| `OPEN` | Active register session or shift currently processing counter orders. | Yes |
| `RECONCILED` | Register drawer verified against `register_reconciliations` records. | Yes |
| `UNPAID` | Generated ticket without an associated tender record in `pos_s06_tenders`. | No |
| `ZREL` | End-of-session register tally confirmed and published to POS export batches. | Yes |

## Reporting Caveats

- Closed reporting for Store s06 POS tables spans 2026-08-01 through 2026-08-11; transactions on 2026-08-12 remain in unbatched session logs prior to end-of-day closure.
- Each operational date logs exactly 2 `pos_s06_z_reports` entries for drawer handover.
- Timestamps and scheduling windows reflect the store's local `America/Los_Angeles` timezone.
- Staffing templates operate within standard opening and transition windows between 05:30 and 13:00.