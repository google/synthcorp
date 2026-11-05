# Store s06 Shift Handover Reference Note

Midday operational state for Store s06 as of 2026-08-23 15:30:00 (`America/Los_Angeles`).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | Terminal drawer operating span recorded in `register_sessions` (420 network sessions). |
| Midday Handover | Operational shift change occurring at 13:00 template cut-off following morning 05:30 open. |
| Z-Report | Final register closing and balancing export stored in `pos_s06_z_reports` (44 runs logged). |
| Cash Reconciliation | Physical drawer count verified in `cash_drawer_counts` against `register_reconciliations`. |

## 2. Bespoke Metric Formulas

- **Average Ticket Size** = SUM(`pos_s06_tickets.gross_amount`) ÷ COUNT(`pos_s06_tickets.id`); baseline is $11.35 across 1,848 tickets ($20,976.93 total).
- **Basket Line Multiplier** = COUNT(`pos_s06_ticket_items.id`) ÷ COUNT(`pos_s06_tickets.id`); baseline is 2.57 items per ticket (4,757 items, $21,612.15 gross, $4.54 average item).
- **Tender Reconciliation Delta** = SUM(`pos_s06_tenders.amount`) − SUM(`pos_s06_tickets.gross_amount`); store s06 tender total is $22,350.95 across 1,785 transactions ($12.52 average tender).
- **Shift Coverage Index** = COUNT(`time_punches.punch_id`) ÷ COUNT(`shift_assignments.assignment_id`) evaluating shift templates from 05:30 to 13:00.

## 3. Status Encodings

| Stored value | Meaning | Counts toward shift sales |
| --- | --- | --- |
| `completed` | Fully tendered ticket record in `pos_s06_tickets`. | Yes |
| `voided` | Pre-tender cancellation recorded in `pos_voids_raw`. | No |
| `refunded` | Post-tender reversal posted to `refunds`. | No |
| `ZREL` | Zero-dollar promotional reward redemption. | No |

## 4. Reporting Caveats

- `pos_s06_z_reports` covers 44 historical shifts from 2026-08-01 through 2026-08-22; the 2026-08-23 midday audit remains provisional until end-of-day settlement.
- Network-wide `register_reconciliations` has 414 records against 420 `register_sessions`; six active or unclosed sessions lack reconciliation rows.
- Tender gross ($22,350.95) exceeds ticket gross ($20,976.93) due to tip line processing and multi-tender splits.
- All Store s06 punches and drawer balances follow `America/Los_Angeles` local time; do not join to UTC timestamps without offset adjustment.