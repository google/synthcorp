# Store s07 Shift Handover Reference Note

Store s07 operational state as of 2026-08-18 15:30:00 (America/Los_Angeles). POS activity records 1,430 tickets ($15,159.32 gross), 3,457 ticket items ($15,590.40), and 1,380 tenders ($16,134.02) across 34 completed Z-reports.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | POS terminal operational window in `register_sessions`; linked to `cash_drawer_counts`. |
| Midday Handover | Transition between opening templates (05:30) and afternoon coverage (13:00). |
| Z-Report | Final end-of-shift register batch balancing stored in `pos_s07_z_reports`. |
| Drawer Variance | Difference between `counted_amount` in `cash_drawer_counts` and system expected totals in `register_reconciliations`. |

## 2. Handover Metrics & Formulas

- **Average Ticket Value** = SUM(`gross_amount`) ÷ COUNT(`ticket_id`) from `pos_s07_tickets` (Store s07 running mean: $10.60 across 1,430 tickets).
- **Basket Line Ratio** = COUNT(`item_id`) from `pos_s07_ticket_items` ÷ COUNT(`ticket_id`) from `pos_s07_tickets` (Store s07 running mean: 2.42 items/ticket; 3,457 items total).
- **Tender Realization Rate** = SUM(`tender_amount`) from `pos_s07_tenders` ($16,134.02 total) ÷ SUM(`gross_amount`) from `pos_s07_tickets` ($15,159.32 total).
- **Staffing Shift Coverage** = COUNT(`time_punches`) ÷ COUNT(`shift_assignments`) for store s07 (network baseline: 1,107 scheduled shifts and 1,107 punches).

## 3. Session Status Encodings

| Stored value | Meaning | Counts toward active coverage |
| --- | --- | --- |
| `OPEN` | Terminal actively transacting; drawer assigned to on-duty cashier. | Yes |
| `CLOSED` | Shift ended; midday drawer counted and balanced. | No |
| `RECONCILED` | Reconciled against `register_reconciliations` and cleared for next operator. | No |

## 4. Reporting Caveats

- `pos_s07_z_reports` contains 34 completed records covering 2026-08-01 through 2026-08-17; current midday sessions for 2026-08-18 remain open until evening close.
- Scheduled shifts use 9 standard templates starting between 05:30 and 13:00; break records must match 1:1 with punches (1,107 chain total).
- Chain register tables (`cash_drawer_counts`, `register_reconciliations`, `register_sessions`) record exactly 324 rows across all 18 network registers.
- All store s07 timestamps operate strictly under `America/Los_Angeles`.