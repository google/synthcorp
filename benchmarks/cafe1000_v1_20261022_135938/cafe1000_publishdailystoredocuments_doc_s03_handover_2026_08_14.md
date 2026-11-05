# Store s03 Shift Handover Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | Bounded terminal session in `register_sessions` linking an employee, cash drawer, and terminal. |
| Z-Report | Final end-of-day register settlement entry recorded in `pos_s03_z_reports`. |
| Midday Handover | Shift transition occurring at 13:00 per latest template boundary in `shift_templates`. |
| Drawer Reconciliation | Cash count validation comparing `cash_drawer_counts` against registered POS tender sums. |

## 2. Bespoke Metrics & Thresholds

- **Average Ticket Value** = SUM(`pos_s03_tickets.ticket_amount`) ÷ COUNT(`pos_s03_tickets.ticket_id`). Store s03 historical baseline is $10.39 ($10,969.19 across 1,056 tickets).
- **Average Item Amount** = SUM(`pos_s03_ticket_items.item_amount`) ÷ COUNT(`pos_s03_ticket_items.item_id`). Store s03 benchmark is $4.45 across 2,541 items.
- **Drawer Cash Variance** = `cash_drawer_counts.counted_amount` − `register_reconciliations.expected_amount`. System variance threshold warning triggers on negative values (total -$16.00 across 108 rows in `int_cash_variances`, averaging -$0.15).
- **Staff Coverage Fulfillment** = COUNT(`time_punches.punch_id`) ÷ COUNT(`shift_assignments.assignment_id`). Baseline across all stores is 1.0 (852 punches matching 852 assignments).

## 3. Status Encodings

| Stored value | Meaning | Counts toward handover |
| --- | --- | --- |
| `ZREL` | Reconciled register batch released and verified. | Yes |
| `ACTIVE_L2` | Active supervisor shift coverage on floor during peak hours. | Yes |
| `OPEN` | Active register session pending final closing count. | No |
| `SYNC_ERR` | POS data transmission error flagged in `pos_sync_errors`. | No |

## 4. Reporting Caveats

- At simulation timestamp 2026-08-14 15:30:00, `pos_s03_z_reports` contains 26 rows ending 2026-08-13; midday 2026-08-14 Z-reports are not yet committed.
- Store s03 raw tickets count 1,056 ($10,969.19) while `pos_s03_tenders` reports 1,015 records ($11,646.62); do not use tender row counts to proxy ticket counts.
- POS export staging batches (`pos_export_batches`) only run through 2026-08-13 with 7 global synchronization failures (`pos_sync_errors`).
- Shift template definitions (`shift_templates`) operate strictly between 05:30 and 13:00; afternoon floor cover requires matching against post-13:00 time punches.