# Store s03 Shift Handover Reference

Operational handover reference for Store s03 covering registers, staffing coverage, and midday settlement data as of 2026-08-27 15:30:00 (America/Los_Angeles).

## Terminology

| Term | Definition |
| --- | --- |
| Register Session | Active POS operating interval from `register_sessions` (492 rows across 24 registers network-wide). |
| Z-Report | Final register settlement summary logged in `pos_s03_z_reports` (52 records for Store s03). |
| Drawer Reconciliation | Cash audit balancing `cash_drawer_counts` (486 rows) against `register_reconciliations` (486 rows). |
| Midday Shift Window | Daytime coverage interval defined in `shift_templates` spanning `05:30` to `13:00`. |

## Metric Formulas and Thresholds

- **Gross Ticket Average** = SUM(`pos_s03_tickets.amount`) ÷ COUNT(`pos_s03_tickets.ticket_id`). Store s03 baseline: $24,639.28 across 2,114 tickets ($11.66 average).
- **Line Item Yield** = SUM(`pos_s03_ticket_items.amount`) ÷ COUNT(`pos_s03_ticket_items.item_id`). Store s03 baseline: $25,372.45 across 5,592 line items ($4.54 average).
- **Tender-to-Ticket Ratio** = SUM(`pos_s03_tenders.amount`) ÷ SUM(`pos_s03_tickets.amount`). Store s03 logged $26,138.70 over 2,037 tender lines against $24,639.28 ticketed (ratio 1.061).
- **Staffing Coverage Variance** = COUNT(`time_punches.punch_id`) − COUNT(`shift_assignments.assignment_id`). Network threshold is 0 (1,634 actual punches matching 1,634 scheduled assignments).

## Reporting Caveats

- Store s03 terminal exports (`pos_s03_tickets`, `pos_s03_tenders`, `pos_s03_z_reports`) span 2026-08-01 through 2026-08-26; tickets for 2026-08-27 are open and pending batch sync at 15:30:00.
- Exactly 11 unmapped records reside in `pos_sync_errors`, which delay reconciliation between store terminal logs and centralized ledger lines.
- Network-wide, 486 `cash_drawer_counts` exist against 492 `register_sessions`, leaving 6 sessions unreconciled at the drawer level.
- Store operating hours and shift punches are pinned to `America/Los_Angeles`; shift comparisons must not convert to UTC before applying the `05:30`–`13:00` template window.