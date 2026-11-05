# Store s02 Shift Handover Reference

Operational state for store s02 through 2026-08-13 15:30:00 (America/Los_Angeles).

## Terminology

| Term | Definition |
| --- | --- |
| Register Session | Active terminal lifecycle in `register_sessions`; paired 1:1 with `cash_drawer_counts`. |
| Z-Report | Terminal closeout batch stored in `pos_s02_z_reports` (36 records, 2026-08-01 to 2026-08-12). |
| Shift Assignment | Scheduled employee work window in `shift_assignments` tied to a `shift_templates` block. |
| Drawer Reconciliation | Variance settlement record in `register_reconciliations` matching tenders to drawer totals. |

## Operational Formulas and Thresholds

- **Cash Variance** = `cash_drawer_counts.counted_amount` − `register_reconciliations.expected_amount`. Systemwide tolerance is $0.00; net historical pool variance is -$11.00 across 90 audit rows in `int_cash_variances`.
- **Store Average Ticket** = `pos_s02_tickets.amount` ÷ COUNT(`pos_s02_tickets.ticket_id`). Store s02 baseline is $10.02 ($15,125.79 gross across 1,509 tickets).
- **Basket Item Density** = COUNT(`pos_s02_ticket_items.item_id`) ÷ COUNT(`pos_s02_tickets.ticket_id`). Baseline attach for s02 is 2.32 items/ticket (3,507 items).
- **Tender Coverage Ratio** = SUM(`pos_s02_tenders.amount`) ÷ SUM(`pos_s02_tickets.amount`). Target ≥ 1.00; s02 sits at 1.055 ($15,964.02 tender across 1,445 payments vs $15,125.79 tickets).

## Status Encodings

| Stored Value | Meaning | Counts Toward Open Coverage |
| --- | --- | --- |
| `OPEN` | Active register session in `register_sessions` accepting tender transactions. | Yes |
| `CLOSED` | Session ended; terminal offline awaiting drawer count. | No |
| `RECONCILED` | Session balanced and posted to `register_reconciliations`. | No |
| `SYNC_ERROR` | Terminal batch blocked from export; 7 records unresolved in `pos_sync_errors`. | No |

## Reporting Caveats

- Shift coverage spans 9 standard `shift_templates` (earliest start 05:30, latest start 13:00); active mid-shift rest logged in `break_records` (791 records) does not sever terminal session ownership.
- Raw store tables (`pos_s02_tickets`, `pos_s02_z_reports`) cover closed business days through 2026-08-12; active transactions on 2026-08-13 remain un-batched in staging until 16:00 Z-close.
- Offline or unmapped drawer totals cannot bypass reconciliation: exactly 234 network sessions correspond to 234 drawer counts and 234 reconciliations.
- All POS terminals operate under `America/Los_Angeles` local time; queries joining `shift_assignments` to `time_punches` must evaluate against the 15:30:00 simulation cutoff.