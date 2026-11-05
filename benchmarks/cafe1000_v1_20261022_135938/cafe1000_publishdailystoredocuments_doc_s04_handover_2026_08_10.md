# Store s04 Shift Handover Reference Note

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | Active register window tracked in `register_sessions` (180 network rows, 2026-08-01 to 2026-08-10). |
| Z-Report | Final balancing batch in `pos_s04_z_reports`; 18 records closed between 2026-08-01 and 2026-08-09. |
| Midday Handover | Shift transition boundary matching the `13:00` template in `shift_templates`. |
| Drawer Reconciliation | Drawer audit matching cash intake in `register_reconciliations` (180 network rows). |

## 2. Bespoke Metric Formulas and Thresholds

- **Drawer Discrepancy** = `cash_drawer_counts.counted_amount` − `pos_s04_tenders.amount`; network variance in `int_cash_variances` totals $-3.00 across 36 rows (average $-0.08).
- **Average Ticket Size** = SUM(`pos_s04_tickets.amount`) ÷ COUNT(`pos_s04_tickets.ticket_id`); s04 historical baseline is $9.94 across 784 tickets ($7,795.96 total gross).
- **Item Multiplier** = COUNT(`pos_s04_ticket_items.item_id`) ÷ COUNT(`pos_s04_tickets.ticket_id`); s04 ratio is 2.33 items/ticket (1,828 items across 784 tickets, $8,017.35 gross).
- **Tender Ticket Value** = SUM(`pos_s04_tenders.amount`) ÷ COUNT(`pos_s04_tenders.tender_id`); s04 tender average is $11.09 across 741 tenders ($8,220.02 gross).

## 3. Reporting Caveats

- `pos_s04_z_reports` coverage ends on 2026-08-09; midday handover at simulation timestamp 2026-08-10 15:30:00 precedes evening Z-report batch creation.
- A health inspection occurred on 2026-08-10 10:00:00 producing 3 records in `inspection_findings` that must be reconciled against the morning shift.
- Staff coverage reflects 596 records in `shift_assignments` operating between the `05:30` opening and `13:00` handover templates.
- Delivery reconciliations for 2026-08-05 hold 20 rows ($181.50) in `ext_dd_reconciliation_20260805` and 20 rows ($195.31) in `ext_ue_reconciliation_20260805`; subsequent cycles have 0 rows.