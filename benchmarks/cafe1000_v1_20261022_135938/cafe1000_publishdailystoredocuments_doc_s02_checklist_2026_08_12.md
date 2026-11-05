# Store s02 Opening, Closing, and Register Settlement Reference

Operational checklist rules for Store s02 covering morning open (05:30), shift handover, register settlement, and sanitation close under timezone America/Los_Angeles.

## Terminology

| Term | Definition |
| --- | --- |
| Z-Report | Final register end-of-day settlement batch in `pos_s02_z_reports` (33 rows, 2026-08-01 to 2026-08-11). |
| Cash Drawer Count | Physical currency tally stored in `cash_drawer_counts` (216 rows system-wide). |
| Sanitation Check | Food contact surface, line cleaning, and wash verification stored in `sanitation_checks` (192 rows). |
| Register Session | Active cashier operational window logged in `register_sessions` (216 rows system-wide). |

## Metric Formulas and Thresholds

- **Cash Variance** = `cash_drawer_counts.actual_amount` − `register_reconciliations.expected_amount`; tracked across 72 rows in `int_cash_variances` with total net variance of $-19.00 (mean $-0.26 per drawer).
- **Average Ticket Size** = SUM(`pos_s02_tickets.total_amount`) ÷ COUNT(`pos_s02_tickets.ticket_id`); s02 baseline is $9.90 across 1,384 tickets ($13,706.78 total).
- **Line Item Velocity** = COUNT(`pos_s02_ticket_items.ticket_item_id`) ÷ COUNT(`pos_s02_tickets.ticket_id`); Store s02 settled 3,190 ticket items ($14,140.85; average line $4.43).
- **Tender Settlement Ratio** = SUM(`pos_s02_tenders.amount`) ÷ SUM(`pos_s02_tickets.total_amount`); Store s02 captured $14,464.87 across 1,326 tender records against $13,706.78 ticket base.

## Status Encodings

| Stored value | Meaning | Counts toward settlement |
| --- | --- | --- |
| `ZREL` | Reconciled register release code recorded in `dim_status_code`. | Yes |
| `ACTIVE_L2` | Active supervisor open status during shift transition. | No |
| `COMPLETED` | Verified checklist routine or closed register count. | Yes |
| `PENDING` | Open drawer count awaiting terminal manager sign-off. | No |

## Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 rows; task audits must join `sanitation_checks` (192 rows) and `pos_s02_z_reports` directly.
- Earliest opening template begins at 05:30 and latest shift template runs through 13:00; tasks outside these bounds require manual manager verification.
- `pos_s02_z_reports` records cover 2026-08-01 through 2026-08-11; 2026-08-12 sessions remain unfinalized until end-of-day register closure.
- Cash discrepancies exceeding $0.00 must be audited against `int_cash_variances` before closing the terminal session.