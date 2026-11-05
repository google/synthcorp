# Store s08 Shift Handover Reference Note

## Terminology

| Term | Definition |
| --- | --- |
| Register Session | Active operational drawer period in `register_sessions` bounded by opening float and close. |
| Z-Report | End-of-day register balancing entry in `pos_s08_z_reports` verifying register terminal close. |
| Shift Assignment | Scheduled partner shift in `shift_assignments` matching one of 9 `shift_templates` (05:30–13:00). |
| Grinder Calibration | Midday espresso grinder grind size record in `grinder_calibrations` (valid dial-in range: 15.0–38.0). |

## Bespoke Metric Formulas & Thresholds

- **Drawer Cash Variance** = `actual_cash_amount` - `expected_cash_amount` from `cash_drawer_counts`; flags review if non-zero.
- **Store s08 Ticket Average** = SUM(`pos_s08_tickets.gross_amount`) / COUNT(`pos_s08_tickets.ticket_id`); cumulative benchmark is $11.03 across 1,988 tickets ($21,931.04 gross).
- **Items Per Ticket** = COUNT(`pos_s08_ticket_items.ticket_item_id`) / COUNT(`pos_s08_tickets.ticket_id`); baseline is 2.52 items (5,003 items across 1,988 tickets).
- **Drawer Reconciliation Rate** = COUNT(`register_reconciliations`) / COUNT(`register_sessions`); network standard is 98.6% (414 reconciliations vs 420 sessions).

## Session and Drawer Status Encodings

| Stored Value | Meaning | Counts Toward Net Sales |
| --- | --- | --- |
| `OPEN` | Active midday trading session accepting customer tenders. | Yes |
| `CLOSED` | Concluded register session awaiting manager reconciliation. | Yes |
| `RECONCILED` | Balanced register session verified against physical drawer count. | Yes |
| `PENDING_AUDIT` | Drawer count flagged with variance requiring district review. | No |

## Reporting Caveats

- Store s08 operates in `America/Los_Angeles`; operational simulation cutoff is 2026-08-23 15:30:00.
- `pos_s08_z_reports` contains 44 historical closed runs through 2026-08-22; intraday 2026-08-23 sessions remain in `register_sessions`.
- Recorded tenders in `pos_s08_tenders` ($23,358.28 across 1,921 tenders) exceed ticket gross ($21,931.04) due to tips and split tenders.
- Midday shift handover requires verifying 368 chain-wide sanitation checks and active partner punches against `time_punches` (1,404 rows).