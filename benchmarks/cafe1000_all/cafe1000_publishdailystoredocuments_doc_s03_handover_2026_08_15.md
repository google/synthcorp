# Store s03 Shift Handover Reference

Store s03 operational window 2026-08-01 to 2026-08-15 15:30:00 (America/Los_Angeles): 1,134 tickets ($11,838.23 gross), 2,739 ticket items ($12,205.55), 1,089 tenders ($12,581.20), and 28 closed Z-reports across terminal registers.

## Terminology

| Term | Definition |
| --- | --- |
| Register Session | Shift drawer duration in `register_sessions`, balanced against `cash_drawer_counts`. |
| Z-Report | End-of-day register closure logged in `pos_s03_z_reports` (28 closed through 2026-08-14). |
| Shift Handover | Midday operational changeover between morning (05:30 start) and afternoon (13:00 start) `shift_templates`. |
| Cash Variance | Discrepancy between drawer counts and expected cash recorded in `int_cash_variances`. |

## Bespoke Metrics & Thresholds

- **Average Ticket** = SUM(`total_amount`) / COUNT(`ticket_id`) from `pos_s03_tickets`. Store s03 standard is $10.44 across 1,134 tickets.
- **Item Attachment Rate** = COUNT(`item_id`) from `pos_s03_ticket_items` / COUNT(`ticket_id`) from `pos_s03_tickets`. Running at 2.42 items per ticket (2,739 items / 1,134 tickets).
- **Cash Discrepancy Tolerance** = SUM(`actual_amount` - `expected_amount`) from `int_cash_variances`. Network variance is -$15.00 across 126 records; threshold alert triggers if single-drawer variance exceeds ±$5.00.
- **Staffing Coverage Ratio** = COUNT(`time_punches`) / COUNT(`shift_assignments`). Current store ratio is 1.00 (905 punches across 905 scheduled assignments).

## Status Encodings

| Stored value | Meaning | Counts toward net sales |
| --- | --- | --- |
| `CLOSED` | Balanced session finalized with a completed Z-report in `register_sessions`. | Yes |
| `OPEN` | Active register session currently conducting trade at handover. | Yes |
| `VOID` | Cancelled line or ticket recorded in `receipt_voids` (225 network rows). | No |
| `SYNC_ERROR` | POS communication queue error stored in `pos_sync_errors` (7 network rows). | No |

## Reporting Caveats

- Handover occurs at 2026-08-15 15:30:00; Z-reports only cover completed trading through 2026-08-14 (28 reports for s03), meaning current-day shift sessions remain open until store close.
- Tender gross ($12,581.20 across 1,089 tenders) exceeds ticket net totals ($11,838.23) due to card-tendered sales tax and tip allocation.
- Shift handovers align to templates 05:30 (morning) and 13:00 (afternoon); break compliance is 1:1 with 905 `break_records` matching 905 `time_punches`.
- System records 7 unresolved `pos_sync_errors`; check pending export queues prior to balancing drawer card settlements ($2,653.86 across 120 settlement batches).