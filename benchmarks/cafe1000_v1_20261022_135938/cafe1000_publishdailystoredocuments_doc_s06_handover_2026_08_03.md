# Store s06 Shift Handover Reference

Operational reference for Store s06 register balancing, midday staffing coverage, and session reconciliation as of 2026-08-03 15:30:00 (America/Los_Angeles).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | Active cashier operating interval tracked in `register_sessions`. |
| Z-Report | Finalized register shift sales settlement stored in `pos_s06_z_reports`. |
| Drawer Count | Cash audit record in `cash_drawer_counts` verified against register transactions. |
| Midday Handover | Staff and terminal transition from morning template (05:30) to afternoon (13:00). |

## 2. Handover Metrics

- **Average Ticket Value** = SUM(`total_amount`) ÷ COUNT(`ticket_id`) from `pos_s06_tickets`; store baseline is $8.80 across 170 tickets ($1,495.70 total).
- **Item Basket Depth** = COUNT(`item_id`) from `pos_s06_ticket_items` ÷ COUNT(`ticket_id`) from `pos_s06_tickets`; benchmark is 2.15 items per ticket (365 lines, $1,556.25 gross).
- **Tender Settlement Ratio** = SUM(`tender_amount`) from `pos_s06_tenders` ÷ SUM(`total_amount`) from `pos_s06_tickets`; baseline is 1.06 ($1,588.28 across 162 tenders due to tips).
- **Drawer Discrepancy** = ABS(`counted_amount` − `expected_amount`) in `cash_drawer_counts`; values exceeding $5.00 require audit in `register_reconciliations`.

## 3. Register & Session Encodings

| Stored value | Meaning | Counts in daily net |
| --- | --- | --- |
| `OPEN` | Terminal actively logging tickets during shift. | Yes |
| `CLOSED` | Terminal audited, balanced, and closed via Z-report. | Yes |
| `RECONCILED` | Register totals matched in `register_reconciliations`. | Yes |
| `SUSPENDED` | Terminal locked during mandatory shift break. | No |

## 4. Operational & Reporting Caveats

- `pos_s06_z_reports` holds 4 completed settlements covering 2026-08-01 through 2026-08-02; 2026-08-03 sessions remain open until scheduled close.
- Shift scheduling utilizes 9 `shift_templates` (earliest start 05:30, latest 13:00); midday handover must match active `time_punches` against `break_records`.
- Store s06 ticket gross ($1,495.70) does not equal tender totals ($1,588.28) because cash tips and electronic tip lines settle directly into tip pools.
- Register timestamps use `America/Los_Angeles`; transactions past 23:59:59 map to the following business day reconciliations.