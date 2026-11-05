# Store s06 Shift Handover Reference Note

Operational window: 2026-08-01 to 2026-08-06 15:30:00, timezone `America/Los_Angeles`. Store s06 records: 400 tickets ($3,597.09), 862 ticket items ($3,729.50), 383 tenders ($3,798.26), and 10 Z-reports.

## Terminology

| Term | Definition |
| --- | --- |
| Register Session | POS operational window tracking drawer state across `register_sessions`, `cash_drawer_counts`, and `register_reconciliations`. |
| Midday Handover | Transition point between morning opening templates (05:30) and afternoon shifts (13:00). |
| Tender | Completed transaction payment in `pos_s06_tenders` (average ticket $9.92). |
| Z-Report | Formal terminal day-close record logged in `pos_s06_z_reports`. |

## Metrics & Thresholds

- **Ticket Average** = SUM(`pos_s06_tickets.total_amount`) ÷ COUNT(`pos_s06_tickets.ticket_id`). Store s06 baseline is $8.99 over 400 tickets.
- **Item Attach Rate** = COUNT(`pos_s06_ticket_items.ticket_item_id`) ÷ COUNT(`pos_s06_tickets.ticket_id`). Store s06 baseline is 2.155 (862 items ÷ 400 tickets).
- **Cash Drawer Variance** = `cash_drawer_counts.closing_cash` − `cash_drawer_counts.expected_cash`. Handover tolerance threshold is $0.00 before reconciliation closure.
- **Staffing Coverage Variance** = COUNT(`time_punches.punch_id`) − COUNT(`shift_assignments.shift_id`). Must equal 0 across active templates.

## Session and Register Status

| Stored Value | Meaning | Counts Toward Open Coverage |
| --- | --- | --- |
| `OPEN` | Register actively transacting in current session | Yes |
| `CLOSED` | Shift ended; drawer balanced and pulled | No |
| `RECONCILED` | Final tender reconciliation matched to Z-report | No |

## Reporting Caveats

- `pos_s06_z_reports` only contains finalized entries through 2026-08-05 (10 reports); active midday sessions on 2026-08-06 do not post to Z-reports until day close.
- Cumulative tender totals ($3,798.26 across 383 tenders) exceed ticket gross revenue ($3,597.09 across 400 tickets) due to tip adjustments and multi-tender splits.
- All store and scheduling timestamps operate in `America/Los_Angeles`; raw UTC queries incorrectly shift 05:30 opening punches into the previous calendar day.
- Network-wide `shift_assignments` (360 rows) exceed `sched_shifts` (294 rows); unmapped punches represent unscheduled operational fill-ins.