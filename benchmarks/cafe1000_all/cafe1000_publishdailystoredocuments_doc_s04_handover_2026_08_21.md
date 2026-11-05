# Store s04 Shift Handover Reference

Operational state as of 2026-08-21 15:30:00 for Store s04 POS registers, shift coverage, and drawer reconciliations.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Midday Handover | Operational transfer occurring at 13:00 between opening shift (05:30 start) and closing shift. |
| Register Session | Single cash drawer operational window tracked in `register_sessions` (378 chain records). |
| Drawer Count | Physical cash audit recorded in `cash_drawer_counts` at shift transition or register close. |
| Z-Report | Final end-of-day register closure record stored in `pos_s04_z_reports` (40 records through 2026-08-20). |

## 2. Shift & Register Metrics

- **Cash Variance** = `cash_drawer_counts.counted_amount` − `register_reconciliations.expected_amount`. Variance tolerance is $0.00; chain-wide net variance is $-18.00 across 234 audited records in `int_cash_variances`.
- **Average Ticket** = SUM(`pos_s04_tickets.total_amount`) ÷ COUNT(`pos_s04_tickets.ticket_id`). Store s04 benchmark is $10.93 ($18,321.95 across 1,676 tickets).
- **Line Item Average** = SUM(`pos_s04_ticket_items.item_amount`) ÷ COUNT(`pos_s04_ticket_items.item_id`). Store s04 average is $4.51 ($18,873.25 across 4,185 items).
- **Tender Realization** = SUM(`pos_s04_tenders.tender_amount`) ÷ COUNT(`pos_s04_tenders.tender_id`). Store s04 average tender is $12.08 across 1,605 tenders.

## 3. Session and Shift Encodings

| Stored value | Meaning | Counts Toward Shift Labor |
| --- | --- | --- |
| `OPEN` | Active register session accepting customer tenders | No |
| `RECONCILED` | Reconciled session with matching count in `register_reconciliations` | No |
| `PUNCHED_IN` | Active employee time record in `time_punches` (1,295 records) | Yes |
| `BREAK` | Scheduled employee rest interval logged in `break_records` (1,295 records) | Yes |

## 4. Reporting Caveats

- Midday handover at 13:00 falls between morning shift templates (earliest 05:30) and afternoon shifts; midday totals exclude unclosed 2026-08-21 registers.
- `pos_s04_z_reports` contains 40 finalized audits spanning 2026-08-01 through 2026-08-20; current day intraday tickets reside in `pos_s04_tickets`.
- Reconciled drawer counts require a 1:1 match across `register_sessions`, `cash_drawer_counts`, and `register_reconciliations` (378 records each).
- Ten chain-wide terminal synchronization issues exist in `pos_sync_errors`; un-synced registers must be cleared before closing drawers.