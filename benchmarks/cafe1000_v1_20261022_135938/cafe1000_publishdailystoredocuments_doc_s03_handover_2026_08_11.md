# Store s03 Shift Handover Reference

Operational state for Store s03 at midday handover as of 2026-08-11 15:30:00 (`America/Los_Angeles`).

## Terminology

| Term | Definition |
| --- | --- |
| Register Session | Bounded POS drawer cycle in `register_sessions` tied to one physical terminal. |
| Midday Handover | Transition between morning shift template (`05:30`) and afternoon template (`13:00`). |
| Z-Report | Finalized end-of-session register tape stored in `pos_s03_z_reports` (20 rows, 2026-08-01 to 2026-08-10). |
| Cash Variance | Discrepancy logged in `int_cash_variances` between drawer count and expected tender. |

## Metrics and Thresholds

- **Average Ticket Value** = SUM(`pos_s03_tickets.amount`) ÷ COUNT(`pos_s03_tickets.ticket_id`). Historical store baseline is $9.93 across 802 tickets ($7,966.76 total).
- **Tender-to-Sales Ratio** = SUM(`pos_s03_tenders.amount`) ÷ SUM(`pos_s03_tickets.amount`). Store s03 closed tenders total $8,472.67 across 770 tender records.
- **Item Attach Rate** = COUNT(`pos_s03_ticket_items.item_id`) ÷ COUNT(`pos_s03_tickets.ticket_id`). Store baseline is 2.34 items/ticket (1,873 items totaling $8,214.25).
- **Drawer Discrepancy** = `cash_drawer_counts.actual_amount` − `cash_drawer_counts.expected_amount`. Network tolerance benchmark is $-0.37/count ($-20.00 cumulative over 54 records).

## Status Encodings

| Stored Value | Meaning | Counts in Session Reconciliation |
| --- | --- | --- |
| `OPEN` | Active register session currently processing sales. | No |
| `RECONCILED` | Session closed with balanced drawer in `register_reconciliations` (198 network rows). | Yes |
| `ZREL` | Verified register Z-report export batch in `pos_s03_z_reports`. | Yes |
| `VOID` | Cancelled line or order in `pos_voids_raw` before payment capture. | No |

## Reporting Caveats

- All operational timestamps, punch clocks, and schedules evaluate under `America/Los_Angeles`.
- Midday shift handover occurs at `13:00`; sessions spanning past `15:30:00` on 2026-08-11 remain unposted in `pos_s03_z_reports`.
- Store s03 ticket item sales ($8,214.25) diverge from header ticket amounts ($7,966.76) due to modifiers and discount lines.
- Shift assignments require joining `shift_templates` against `shift_assignments` matching the `05:30` and `13:00` start times.