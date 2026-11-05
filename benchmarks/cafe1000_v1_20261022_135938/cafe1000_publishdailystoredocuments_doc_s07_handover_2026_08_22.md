# Store s07 Shift Handover Reference Note

Operational snapshot at 2026-08-22 15:30:00 covering Store s07 register activity, shift labor coverage, and register balancing.

## Terminology

| Term | Definition |
| --- | --- |
| Register Session | Active POS terminal operational window from `register_sessions` (402 network sessions, 2026-08-01 to 2026-08-22). |
| Z-Report | End-of-day register closing report in `pos_s07_z_reports` (42 generated runs between 2026-08-01 and 2026-08-21). |
| Shift Assignment | Scheduled labor block from `shift_assignments` matching one-to-one with `time_punches` (1,349 rows network-wide). |
| Drawer Reconciliation | Cash settlement audit logged in `register_reconciliations` paired with `cash_drawer_counts` (396 rows each). |

## Handover Metrics & Formulas

- **Store s07 Ticket Average** = SUM(`pos_s07_tickets.gross_amount`) ÷ COUNT(`pos_s07_tickets.ticket_id`). Yields $10.90 across 1,759 tickets ($19,164.55 gross).
- **Store s07 Item Basket Ratio** = COUNT(`pos_s07_ticket_items.item_id`) ÷ COUNT(`pos_s07_tickets.ticket_id`). Averages 2.47 items/ticket (4,352 items, $19,718.75 gross at $4.53 avg item value).
- **Store s07 Tender Average** = SUM(`pos_s07_tenders.tender_amount`) ÷ COUNT(`pos_s07_tenders.tender_id`). Runs at $12.02 across 1,695 tenders ($20,369.70 gross).
- **Drawer Balancing Variance** = `cash_drawer_counts.actual_amount` − `cash_drawer_counts.expected_amount`, posted directly to `register_reconciliations`.

## Shift Encodings & Templates

| Stored value | Meaning | Counts toward active labor |
| --- | --- | --- |
| `05:30` | Opening shift start template in `shift_templates`. | Yes |
| `13:00` | Midday shift handover template in `shift_templates`. | Yes |
| `ZREL` | Zero-value promotional release tracked in `member_zrel_count_2026_08_22`. | No |

## Reporting Caveats

- `pos_s07_z_reports` closed periods end on 2026-08-21 (42 records); intraday tickets for 2026-08-22 remain unclosed until the evening Z-batch executes.
- Store s07 tenders (1,695 rows) do not match tickets (1,759 rows) due to multi-item combined tenders and unfinalized split payments.
- Network POS sync exceptions (`pos_sync_errors`, 10 rows) must be audited prior to running midday drawer variance settlements.
- Shift assignments match time punches and break records exactly (1,349 rows each network-wide across 112 employees).