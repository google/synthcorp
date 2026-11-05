# Store s03 Shift Handover Reference Note

Store s03 operational state through 2026-08-05 15:30:00: 320 tickets ($3,072.04), 737 ticket items ($3,164.75), 304 tenders ($3,247.14), and 8 closed Z-reports (2026-08-01 to 2026-08-04).

## Terminology

| Term | Definition |
| --- | --- |
| Midday Handover | Operational transfer at 15:30:00 between morning template (05:30 start) and afternoon shift assignments. |
| Register Session | Active POS drawer cycle tracked across `register_sessions` and `cash_drawer_counts`. |
| Z-Report | Final end-of-day register balancing entry in `pos_s03_z_reports`. |
| Time Punch | Attendance record in `time_punches` matched to `shift_assignments` (294 total rows). |

## Bespoke Metrics & Thresholds

- **Average Ticket Value** = SUM(`pos_s03_tickets.gross_amount`) ÷ COUNT(`pos_s03_tickets.ticket_id`); baseline is $9.60 across 320 tickets.
- **Item Attachment Rate** = COUNT(`pos_s03_ticket_items.line_id`) ÷ COUNT(`pos_s03_tickets.ticket_id`); baseline is 2.30 items/ticket (737 items across 320 tickets).
- **Average Tender Amount** = SUM(`pos_s03_tenders.amount`) ÷ COUNT(`pos_s03_tenders.tender_id`); baseline is $10.68 across 304 tenders.
- **Cash Drawer Variance** = `cash_drawer_counts.actual_amount` − `cash_drawer_counts.expected_amount`; discrepancy exceeding ±$5.00 triggers flagged reconciliation in `register_reconciliations`.

## Session & Register Status Encodings

| Stored Value | Meaning | Counts Toward Revenue |
| --- | --- | --- |
| `OPEN` | Active register session during business hours; drawer currently operating. | Yes |
| `CLOSED` | Terminal shift closed; batch generated for daily balancing. | Yes |
| `RECONCILED` | Final balanced session matched to `pos_s03_z_reports` (8 records posted). | Yes |
| `SUSPENDED` | Midday drawer pause for physical count or network maintenance. | No |

## Reporting Caveats

- `pos_s03_z_reports` contains 8 reports covering 2026-08-01 through 2026-08-04; the 2026-08-05 midday session remains open until close.
- Cumulative tenders in `pos_s03_tenders` ($3,247.14) exceed gross tickets ($3,072.04) due to split tenders and non-ticket transactions.
- System labor tracking spans 294 `time_punches` and 294 `break_records` across network shifts, exceeding the 240 scheduled shifts in `sched_shifts`.
- Earliest shift template starts at 05:30 and latest mid-shift starts at 13:00; midday handover at 15:30:00 captures overlap across both roster blocks.