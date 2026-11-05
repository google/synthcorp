# Store s08 Shift Handover Reference Note

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | Active POS shift lifecycle recorded in `register_sessions` and balanced in `register_reconciliations`. |
| Z-Report | Final end-of-day register closing report generated in `pos_s08_z_reports`. |
| Midday Turnover | Handover boundary aligned to `shift_templates` operating between 05:30 and 13:00. |
| Drawer Variance | Difference between physical cash and expected drawer totals logged in `int_cash_variances`. |

## 2. Bespoke Metric Formulas

- **Ticket Average** = SUM(`pos_s08_tickets.gross_amount`) ÷ COUNT(`pos_s08_tickets.ticket_id`). Store s08 baseline: $9.41 across 722 tickets ($6,796.89 total).
- **Item Average Price** = SUM(`pos_s08_ticket_items.amount`) ÷ COUNT(`pos_s08_ticket_items.item_id`). Store s08 baseline: $4.33 across 1,618 items ($7,009.75 total).
- **Tender Ticket Rate** = SUM(`pos_s08_tenders.amount`) ÷ COUNT(`pos_s08_tenders.tender_id`). Store s08 baseline: $10.36 across 699 tenders ($7,243.80 total).
- **Cash Variance Discrepancy** = `cash_drawer_counts.actual_amount` − `cash_drawer_counts.expected_amount`. Chainwide total is $-1.00 across 18 audited records; flag any shift where absolute variance > $0.00.

## 3. Status Encodings

| Stored value | Meaning | Counts toward revenue |
| --- | --- | --- |
| `OPEN` | Live session active at POS terminal; awaiting end-of-shift drawer count. | No |
| `CLOSED` | Completed register shift with drawer count entered; pending audit. | Yes |
| `RECONCILED` | Balanced drawer report matching `register_reconciliations`. | Yes |
| `VOID` | Cancelled register ticket or item movement; excluded from sales. | No |

## 4. Reporting Caveats

- `pos_s08_z_reports` contains 16 completed reports through 2026-08-08; midday transactions for 2026-08-09 (prior to simulation snapshot 15:30:00) remain open in `register_sessions`.
- Tender revenue ($7,243.80, 699 rows) exceeds ticket gross revenue ($6,796.89, 722 rows) due to tip settlements and card surcharges recorded in POS tender flows.
- Morning staffing coverage ends at 13:00 according to `shift_templates`; second-shift punches must be verified directly against `sched_time_clock`.
- Timestamps are stored relative to `America/Los_Angeles`; local POS register operational hours must not be joined directly to UTC timestamps without conversion.