# Store s07 Shift Handover Reference Note

Store s07 operational state through 2026-08-23 15:30:00: 1,855 POS tickets ($20,582.75 gross amount, $11.10 average ticket), 4,665 ticket items ($21,173.55), 1,788 tenders ($21,889.08), and 44 Z-reports logged through 2026-08-22.

## Terminology

| Term | Definition |
| --- | --- |
| Register Session | Terminal operating window in `register_sessions` bounded by drawer float and closing count. |
| Shift Handover | Operational transfer between morning (template start 05:30) and afternoon (template start 13:00) coverage. |
| Z-Report | Terminal end-of-day register closing export stored in `pos_s07_z_reports` (44 reports total). |
| Cash Drawer Count | Physical currency tally recorded in `cash_drawer_counts` and balanced in `register_reconciliations`. |

## Metrics & Thresholds

- **Average Ticket Value** = SUM(`pos_s07_tickets.gross_amount`) ÷ COUNT(`pos_s07_tickets.ticket_id`). Store baseline is $11.10.
- **Item Attach Rate** = COUNT(`pos_s07_ticket_items.item_id`) ÷ COUNT(`pos_s07_tickets.ticket_id`). Benchmark is 2.51 items/ticket (4,665 items across 1,855 tickets).
- **Drawer Cash Variance** = ABS(`cash_drawer_counts.actual_amount` − `register_reconciliations.expected_amount`). Any variance > $5.00 triggers supervisor sign-off.
- **Midday Coverage Rate** = COUNT(`time_punches.punch_id`) ÷ COUNT(`shift_assignments.assignment_id`) for shifts overlapping 13:00.

## Status Encodings

| Stored Value | Meaning | Counts Toward Register Total |
| --- | --- | --- |
| `OPEN` | Active register session accepting customer orders. | Yes |
| `CLOSED` | Terminal shift concluded; pending drawer count entry. | Yes |
| `RECONCILED` | Drawer balance verified against expected cash in `register_reconciliations`. | Yes |
| `VOID` | Cancelled transaction in `pos_voids_raw`; removed prior to payment collection. | No |

## Reporting Caveats

- Store s07 Z-report tables capture 44 completed daily reports from 2026-08-01 through 2026-08-22; intraday 2026-08-23 numbers remain in unclosed session buffers.
- Tender totals ($21,889.08 across 1,788 records) exceed ticket totals ($20,582.75) because card settlement lines include customer tips.
- Morning and afternoon shifts follow predefined `shift_templates` spanning 05:30 to 13:00 start times.