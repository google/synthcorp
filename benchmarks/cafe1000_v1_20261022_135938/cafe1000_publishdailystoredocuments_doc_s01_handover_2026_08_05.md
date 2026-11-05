# Store s01 Shift Handover Reference Note

Operational snapshot as of 2026-08-05 15:30:00 (America/Los_Angeles).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | Active till period tracked in `register_sessions` and balanced against `cash_drawer_counts`. |
| Midday Handover | Mid-operational shift review conducted at 15:30:00 between opening and closing crews. |
| Z-Report | Final register end-of-day settlement stored in `pos_s01_z_reports` (12 records through 2026-08-04). |
| Ticket Item | Discrete sold menu line item logged in `pos_s01_ticket_items` (1,145 units, $4,939.00 gross). |

## 2. Bespoke Metrics & Thresholds

- **Average Ticket Value** = SUM(`pos_s01_tickets.amount`) ÷ COUNT(`pos_s01_tickets.ticket_id`); baseline is $9.44 across 510 tickets ($4,813.82 gross).
- **Tender Variance** = SUM(`pos_s01_tenders.amount`) − SUM(`pos_s01_tickets.amount`); Store s01 recorded $5,113.26 across 494 tenders vs $4,813.82 ticketed.
- **Item Attachment Rate** = COUNT(`pos_s01_ticket_items.item_id`) ÷ COUNT(`pos_s01_tickets.ticket_id`); Store s01 operational level is 2.25 items per ticket.
- **Labor Punch Coverage** = COUNT(`time_punches.punch_id`) ÷ COUNT(`shift_assignments.assignment_id`); network ground truth is 1.0 (294 punches across 294 assignments).

## 3. Shift & Register Encodings

| Stored value | Meaning | Shift Handover Inclusion |
| --- | --- | --- |
| `05:30` | Opening shift template start time across store schedules. | Yes |
| `13:00` | Midday transition shift template latest start time. | Yes |
| `America/Los_Angeles` | Base store operating timezone for all 20 network stores. | Yes |

## 4. Reporting Caveats

- Midday handover runs at 2026-08-05 15:30:00; `pos_s01_z_reports` only contains settled reports through 2026-08-04 (12 batches).
- Ticket count (510) exceeds tender count (494) due to open, unfinalized register sessions active during midday changeover.
- Network-level POS export batches are complete only through 2026-08-04 (32 batches); intra-day 2026-08-05 numbers must be queried from raw store POS tables.
- Systemwide returns show 8 refunds ($24.00) and 75 voids; do not treat voids as cash refunds during midday till balancing.