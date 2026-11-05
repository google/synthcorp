# Store s05 Shift Handover Reference

Operational window 2026-08-01 through 2026-08-11 15:30:00 PST. Store s05 cumulative POS baseline: 838 tickets ($8,305.07), 1,944 ticket items ($8,539.35), 808 tenders ($8,752.75), and 20 Z-reports.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | Continuous drawer interval tracked in `register_sessions` (198 network-wide). |
| Midday Handover | Operational cashier changeover at 13:00 following opening `shift_templates` (05:30–13:00). |
| Cash Drawer Count | Physical count entry stored in `cash_drawer_counts` paired with `register_reconciliations`. |
| Z-Report | Final register daily balancing report in `pos_s05_z_reports` (20 records). |

## 2. Metric Formulas and Thresholds

- **Average Ticket Value** = SUM(`pos_s05_tickets.amount`) ÷ COUNT(`ticket_id`). Store s05 operates at $9.91 average ticket.
- **Cash Drawer Variance** = `actual_cash_amount` − `expected_cash_amount` from `cash_drawer_counts`. Flag any non-zero session; network benchmark is $-20.00 across 54 rows in `int_cash_variances`.
- **Shift Staffing Coverage** = COUNT(`time_punches.punch_id`) ÷ COUNT(`shift_assignments.assignment_id`). Coverage standard is 1.00 (663 punches across 663 scheduled assignments).
- **Average Item Revenue** = SUM(`pos_s05_ticket_items.item_amount`) ÷ COUNT(`item_id`). Store s05 target is $4.39 per line item.

## 3. Register & Session Encodings

| Stored value | Meaning | Counts toward active shift |
| --- | --- | --- |
| `OPEN` | Active drawer session receiving customer tenders in `register_sessions`. | Yes |
| `SUSPENDED` | Register paused for midday count or break coverage. | Yes |
| `CLOSED` | Completed session matched with a `cash_drawer_counts` closing row. | No |
| `RECONCILED` | Balanced drawer verified in `register_reconciliations`. | No |

## 4. Reporting Caveats

- `pos_s05_z_reports` contains 20 reports through 2026-08-10; midday 2026-08-11 transactions remain in open sessions until day-close export.
- Store s05 timestamps operate strictly in `America/Los_Angeles` local time.
- Voids post to `receipt_voids` (166 network records) and never appear in `refunds` (16 records, $72.00 total).
- Third-party delivery dispatches (633 DoorDash, 561 UberEats orders) bypass physical register drawers and reconcile via `dd_payouts` and `ue_settlements`.