# Store s08 Staff Meeting Minutes - Week Ending 2026-08-14 18:00:00

## 1. Operational Terminology

| Term | Definition |
| --- | --- |
| Shift Allocation | Scheduled employee assignment in `sched_shifts` mapped to `shift_templates` (earliest 05:30, latest 13:00). |
| Register Reconciliation | Daily balancing of tender totals against counts in `pos_s08_z_reports` and `cash_drawer_counts`. |
| Cash Variance | Discrepancy logged in `int_cash_variances` comparing register cash to counted drawer balances. |
| Guest Ticket | Support or survey inquiry recorded in `zd_tickets` or `survey_responses`. |

## 2. Metric Formulas and Thresholds

- **Average Ticket Value** = SUM(`amount`) ÷ COUNT(`ticket_id`) from `pos_s08_tickets`; benchmark is $10.13 across 1,159 tickets ($11,742.09 total revenue).
- **Item Sales per Ticket** = COUNT(`ticket_item_id`) ÷ COUNT(`ticket_id`) from `pos_s08_ticket_items` and `pos_s08_tickets`; baseline is 2.36 items (2,732 items, $12,104.85).
- **Average Tender Amount** = SUM(`tender_amount`) ÷ COUNT(`tender_id`) from `pos_s08_tenders`; baseline is $11.18 across 1,119 tender events ($12,513.69 total).
- **Network Cash Variance Rate** = SUM(`variance_amount`) ÷ COUNT(`variance_id`) from `int_cash_variances`; network average is -$0.15 per event across 108 logged variances (-$16.00 total).

## 3. Reconciliation and Shift Encodings

| Stored value | Meaning | Counts toward reconciliation |
| --- | --- | --- |
| `BALANCED` | POS drawer matches counted tenders in `pos_s08_z_reports`. | Yes |
| `VARIANCE` | Cash mismatch recorded in `int_cash_variances`. | Yes |
| `COMPLETED` | Worked shift verified in `sched_time_clock` (374 staged punches). | Yes |
| `OPEN` | Unassigned slot in `sched_open_shifts` (0 rows currently open). | No |

## 4. Reporting Caveats

- Store s08 POS metrics reflect 26 Z-reports spanning 2026-08-01 through 2026-08-13; trades on 2026-08-14 settle after the 18:00:00 meeting cut-off.
- Guest feedback reporting draws from 96 survey responses across 16 customer surveys and 257 CSAT ratings across 365 Zendesk tickets.
- Store shift scheduling templates run strictly between 05:30 and 13:00 window bounds across 374 staged shifts.
- Goodwill and refund entries are processed centrally via customer support: 201 goodwill credits ($2,052.50) and 201 refund requests ($2,387.50).