# Store s01 Shift Handover Note

Operational status as of 2026-08-27 15:30:00 (America/Los_Angeles) covering store s01 midday handover, POS drawer balancing, and labor coverage.

## Terminology

| Term | Definition |
| --- | --- |
| Register Session | Active POS cashier work period between opening float and closing count in `register_sessions`. |
| Z-Report | End-of-day register closure record in `pos_s01_z_reports` reconciling declared tender to system totals. |
| Time Punch | Shift clock-in/clock-out event recorded in `time_punches` matching `shift_assignments`. |
| Midday Handover | Operational transfer occurring after morning peak; reallocates floor stations and drawer custody. |

## Bespoke Metric Formulas & Operational Targets

- **Midday Ticket Gross** = SUM(`pos_s01_tickets.total_amount`); store s01 cumulative total is $39,171.43 across 3,360 tickets (avg $11.66/ticket).
- **Modifier Attach Rate** = COUNT(`receipt_line_modifiers.modifier_id`) ÷ COUNT(`pos_s01_ticket_items.item_id`); s01 ticket items total 8,863 ($40,293.40 gross).
- **Tender Variance** = SUM(`pos_s01_tenders.amount`) − SUM(`pos_s01_tickets.total_amount`); tender records total 3,265 ($41,730.39 gross).
- **Staffing Coverage Rate** = COUNT(`time_punches.punch_id`) ÷ COUNT(`shift_assignments.shift_id`); network tracks 1,634 shift assignments and 1,634 punches.

## Status Encodings

| Stored value | Meaning | Active in Handover |
| --- | --- | --- |
| `OPEN` | Active register session accepting customer transactions. | Yes |
| `CLOSED` | Completed session finalized with drawer reconciliation count. | No |
| `RECONCILED` | Balanced drawer count matching pos tenders in `register_reconciliations`. | No |
| `SUSPENDED` | Paused terminal session during cashier meal break. | Yes |

## Reporting Caveats

- `pos_s01_z_reports` contains 78 closed batch records through 2026-08-26; active sessions on 2026-08-27 post at day close.
- Store shift templates span 05:30 to 13:00; midday changeover handovers reconcile opening drawers before afternoon trade.
- Offline POS tender sync errors (11 recorded chain-wide) must be cleared in `pos_sync_errors` prior to drawer drop.
- Cash drawer reconciliations require counts in `cash_drawer_counts` (486 chain-wide rows) before transferring terminal responsibility.