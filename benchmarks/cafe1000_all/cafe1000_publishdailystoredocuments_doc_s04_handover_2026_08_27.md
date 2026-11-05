# Store s04 Shift Handover Reference Note

## Terminology

| Term | Definition |
| --- | --- |
| Midday Handover | Shift change at 2026-08-27 15:30:00 transitioning from morning template (`05:30`) to closing staff. |
| Register Session | Active POS terminal drawer cycle recorded in `register_sessions` (492 system-wide sessions). |
| Z-Report | Final end-of-day register closure record in `pos_s04_z_reports` reconciling tendered receipts. |
| Drawer Count | Physical cash audit logged in `cash_drawer_counts` prior to reconciliation. |

## Bespoke Metrics & Thresholds

- **Register Tender Ratio** = SUM(`pos_s04_tenders.amount`) ÷ SUM(`pos_s04_tickets.total_amount`); store s04 totals $26,419.51 across 2,069 tenders against $24,992.75 gross across 2,162 tickets.
- **Ticket Item Density** = COUNT(`pos_s04_ticket_items.item_id`) ÷ COUNT(`pos_s04_tickets.ticket_id`); s04 midday baseline is 2.62 items per ticket (5,669 items across 2,162 tickets).
- **Grinder Calibration Range** = Target espresso grind threshold in `grinder_calibrations`, bound between 15.0 and 38.0 seconds.
- **Drawer Variance Alert** = ABS(`cash_drawer_counts.counted_amount` − `register_reconciliations.expected_amount`); system-wide mean variance is -$0.11 across 342 logged variances.

## Status Encodings

| Stored value | Meaning | Counts toward shift active |
| --- | --- | --- |
| `OPEN` | Active register session accepting customer tenders in `register_sessions`. | Yes |
| `RECONCILED` | Balanced drawer count matching `register_reconciliations` (486 chain records). | No |
| `ZREL` | Loyalty member scan attached to ticket without active profile issues. | Yes |
| `UNPAID` | Stored order ticket without completed payment row in `receipt_payments`. | No |

## Reporting Caveats

- Store s04 reports 52 historical Z-reports spanning 2026-08-01 through 2026-08-26; midday sessions on 2026-08-27 remain open and unfinalized.
- Staffing records in `shift_assignments` (1,634 rows) match `time_punches` (1,634) and `break_records` (1,634) 1:1; template start is 05:30.
- Sync health must confirm no pending rows in `pos_sync_errors` (11 enterprise sync errors recorded) prior to running afternoon drawer balances.
- Third-party delivery dispatches (`dd_orders` 1,514; `ue_orders` 1,457) bypass POS cash drawers and reconcile via weekly settlement exports.