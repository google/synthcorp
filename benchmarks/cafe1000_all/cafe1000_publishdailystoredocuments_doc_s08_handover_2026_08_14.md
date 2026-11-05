# Store s08 Shift Handover Operational Reference

Operational state as of 2026-08-14 15:30:00 (America/Los_Angeles). Store s08 activity covers 1,159 tickets ($11,742.09 gross), 2,732 ticket items ($12,104.85), 1,119 tenders ($12,513.69), and 26 Z-reports (2026-08-01 to 2026-08-13).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Midday Handover | Shift boundary at 13:00 transferring register control from morning template (05:30 start). |
| Register Session | Active drawer allocation row in `register_sessions`, balanced by `cash_drawer_counts`. |
| Z-Report | Final end-of-day register balancing record in `pos_s08_z_reports` (`pos_z_reports`). |
| Tip Allocation | Shift gratuity distribution logged in `tip_pools` prior to card settlement. |

## 2. Bespoke Metrics & Thresholds

- **Cash Drawer Variance** = `actual_amount` − `expected_amount` from `cash_drawer_counts`; variance != $0.00 flags manager reconciliation in `register_reconciliations`.
- **Average Ticket Value** = SUM(`total_amount`) ÷ COUNT(`ticket_id`) from `pos_s08_tickets`; Store s08 operational baseline is $10.13.
- **Item Attach Rate** = COUNT(`item_id`) from `pos_s08_ticket_items` ÷ COUNT(`ticket_id`) from `pos_s08_tickets`; Store s08 baseline is 2.36 items/ticket (2,732 items / 1,159 tickets).
- **Shift Coverage Ratio** = COUNT(`punch_id`) from `time_punches` ÷ COUNT(`assignment_id`) from `shift_assignments`; must evaluate to 1.00 per scheduled shift template.

## 3. Register & Session Status Encodings

| Stored value | Meaning | Included in Shift Reconciliation |
| --- | --- | --- |
| `OPEN` | Active register session accepting transactions. | No |
| `CLOSED` | Balanced session finalized with cash drawer count. | Yes |
| `RECONCILED` | Terminal balanced against card processor batches. | Yes |
| `ZREL` | Zero-balance loyalty transaction without tender. | No |

## 4. Reporting Caveats

- `pos_s08_z_reports` captures 26 closing summaries across 2026-08-01 through 2026-08-13; midday handovers do not write Z-reports and rely strictly on interim `cash_drawer_counts`.
- Total tender gross in `pos_s08_tenders` ($12,513.69) exceeds ticket items ($12,104.85) due to tips and card processing surcharges.
- Shift assignments adhere to templates spanning 05:30 to 13:00; punches spanning past 13:00 require matching entries in `break_records`.
- Offline POS transactions pending sync log in `pos_sync_errors` (7 rows system-wide) and must be resolved before finalizing daily reconciliations.