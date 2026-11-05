# Store s05 Shift Handover Reference

Operational state as of 2026-08-24 15:30:00 (`America/Los_Angeles`).

## Terminology

| Term | Definition |
| --- | --- |
| Register Session | Active POS assignment in `register_sessions` mapped to physical hardware in `registers`. |
| Z-Report | Final end-of-day balancing record stored in `pos_s05_z_reports`. |
| Midday Handover | Shift change event at 15:30:00 transitioning morning opening staff to afternoon coverage. |
| Drawer Reconciliation | Cash settlement pairing `cash_drawer_counts` to `register_reconciliations`. |

## Bespoke Metrics & Thresholds

- **Average Ticket Amount** = SUM(`pos_s05_tickets.gross_amount`) ÷ COUNT(`pos_s05_tickets.ticket_id`). Store s05 baseline is $11.41 across 1,984 tickets ($22,627.96 total).
- **Tender Coverage Ratio** = COUNT(`pos_s05_tenders.tender_id`) ÷ COUNT(`pos_s05_tickets.ticket_id`). Store s05 baseline is 0.969 (1,922 tenders vs. 1,984 tickets).
- **Items Per Ticket** = COUNT(`pos_s05_ticket_items.item_id`) ÷ COUNT(`pos_s05_tickets.ticket_id`). Store s05 benchmark is 2.58 items (5,118 items across 1,984 tickets).
- **Drawer Discrepancy Flag** = ABS(`cash_drawer_counts.counted_amount` − `cash_drawer_counts.expected_amount`). Any variance > $0.00 requires supervisor sign-off before closing `register_sessions`.

## Status Encodings

| Stored value | Meaning | Counts toward shift totals |
| --- | --- | --- |
| `OPEN` | Active register session in `register_sessions`; drawer currently operational. | Yes |
| `CLOSED` | Finalized register session linked to completed `pos_s05_z_reports`. | Yes |
| `RECONCILED` | Balanced drawer matched in `register_reconciliations`. | Yes |
| `DISCREPANT` | Unbalanced drawer posting non-zero rows in `int_cash_variances`. | No |

## Reporting Caveats

- Closed reports in `pos_s05_z_reports` cover through 2026-08-23 (46 rows); the 2026-08-24 midday shift operates under open `register_sessions` until night closing.
- Shift assignments originate from templates starting at 05:30 and 13:00; time punches active at 15:30:00 overlap both shift rosters in `shift_assignments`.
- Total tender gross in `pos_s05_tenders` ($24,031.44) exceeds ticket revenue ($22,627.96) due to tips and split transactions.
- Filter queries explicitly by store identifier `s05`; network-wide register sessions total 438 rows and drawer counts total 432 rows.