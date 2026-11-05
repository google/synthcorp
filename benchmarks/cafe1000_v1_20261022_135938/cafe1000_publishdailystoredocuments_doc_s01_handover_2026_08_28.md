# Store s01 Shift Handover Reference

Midday handover operational reference for Store s01 covering register sessions, terminal balances, staffing coverage, and register reconciliation as of 2026-08-28 15:30:00 (America/Los_Angeles).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | Terminal shift recorded in `register_sessions`, balanced by `pos_s01_z_reports`. |
| Midday Handover | Transition between morning shift template (`05:30`) and afternoon coverage (`13:00`). |
| Drawer Variance | Net difference between physical cash count and expected terminal tender balance. |

## 2. Bespoke Metrics & Thresholds

- **Average Ticket Amount** = SUM(`total_amount`) ÷ COUNT(`ticket_id`) from `pos_s01_tickets`. Historical store baseline is $11.71 ($40,707.42 across 3,475 tickets).
- **Line Item Attach Rate** = COUNT(`ticket_item_id`) ÷ COUNT(`ticket_id`) from `pos_s01_ticket_items` and `pos_s01_tickets`. Store s01 baseline is 2.65 items per ticket (9,204 items across 3,475 tickets).
- **Average Item Price** = SUM(`amount`) ÷ COUNT(`ticket_item_id`) in `pos_s01_ticket_items`. Baseline is $4.55 ($41,876.70 total item sales).
- **Drawer Discrepancy Escalation** = ABS(`counted_amount` − `expected_amount`) in `cash_drawer_counts`. Variances over $10.00 require immediate supervisor sign-off before closing `register_reconciliations`.

## 3. Register & Session Encodings

| Stored value | Meaning | Counts toward active coverage |
| --- | --- | --- |
| `OPEN` | Active register session assigned to staff cashier | Yes |
| `SUSPENDED` | Temporary midday hold during cash drawer counts | No |
| `CLOSED` | Shift ended; terminal closed and Z-report printed | No |
| `RECONCILED` | Drawer count verified in `register_reconciliations` | No |

## 4. Reporting Caveats

- Store s01 operates 3 physical POS terminals, totaling 81 `pos_s01_z_reports` between 2026-08-01 and 2026-08-27; 2026-08-28 midday sessions remain open until close.
- Cumulative tenders in `pos_s01_tenders` ($43,359.41 across 3,376 records) exceed ticket totals ($40,707.42) due to gift card load receipts and line modifications ($23,690.25 chain-wide modifiers).
- Shift change schedules follow `shift_templates` (earliest `05:30`, midday transition `13:00`).
- Store clock punches are recorded in `time_punches` (1,682 total records) and must balance against scheduled `shift_assignments` before finalizing shift handover.