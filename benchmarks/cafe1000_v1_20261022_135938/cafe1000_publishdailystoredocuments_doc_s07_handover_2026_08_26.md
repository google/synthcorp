# Store s07 Shift Handover Reference

Operational state for Store s07 as of 2026-08-26 15:30:00 across 2,102 tickets ($24,084.80 gross revenue, $11.46 average ticket).

## Terminology

| Term | Definition |
| --- | --- |
| Midday Handover | Operational transition at 15:30:00 between morning template (05:30) and afternoon shifts. |
| Z-Report | Final balancing record generated in `pos_s07_z_reports` (50 batches filed through 2026-08-25). |
| Register Session | Active terminal session in `register_sessions`; balanced via `register_reconciliations`. |
| Drawer Count | Physical cash audit recorded in `cash_drawer_counts` (468 records system-wide). |

## Handover Metrics

- **Average Ticket** = SUM(`pos_s07_tickets.gross_amount`) ÷ COUNT(`pos_s07_tickets.ticket_id`). Store s07 target baseline is $11.46.
- **Attachment Rate** = COUNT(`pos_s07_ticket_items.item_id`) ÷ COUNT(`pos_s07_tickets.ticket_id`). Store s07 volume is 5,446 items on 2,102 tickets (2.59 items/ticket; $24,770.65 item gross).
- **Tender Variance** = SUM(`pos_s07_tenders.amount`) − SUM(`pos_s07_tickets.gross_amount`). Store s07 tender total is $25,605.84 across 2,026 tenders.
- **Coverage Ratio** = COUNT(`time_punches.punch_id`) ÷ COUNT(`shift_assignments.shift_id`). System-wide requirement is 1.00 (1,577 punches to 1,577 assignments).

## Session and Register Status Encodings

| Stored value | Meaning | Counts toward Handover |
| --- | --- | --- |
| `OPEN` | Active register session; mid-shift cash drops unposted | Yes (Work-in-progress) |
| `RECONCILED` | Balanced drawer count matches terminal sales via `register_reconciliations` | Yes (Finalized) |
| `DISCREPANT` | Variance detected between `cash_drawer_counts` and system total | Yes (Requires Flag) |
| `SUSPENDED` | Register locked during staff meal break or shift swap | No |

## Reporting Caveats

- As of simulation timestamp 2026-08-26 15:30:00, all August 26 shift sessions are open; `pos_s07_z_reports` covers completed dates from 2026-08-01 through 2026-08-25 only.
- Store s07 tender sums ($25,605.84) exceed ticket totals ($24,084.80) due to tips and split tenders recorded in `pos_s07_tenders`.
- Shift templates range strictly from 05:30 to 13:00; coverage between 13:00 and 15:30:00 must be verified against `time_punches` rather than template defaults.
- Item gross in `pos_s07_ticket_items` ($24,770.65) reflects pre-discount lines; query net revenue by joining `pos_discounts_raw`.