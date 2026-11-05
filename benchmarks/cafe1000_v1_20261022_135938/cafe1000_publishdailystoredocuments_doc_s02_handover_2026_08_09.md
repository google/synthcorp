# Store s02 Shift Handover Reference Note

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | POS terminal session bounded by opening float and closing drawer counts (`register_sessions`). |
| Midday Handover | Operational shift change between the 05:30 opening shift and the 13:00 schedule (`shift_templates`). |
| Cash Variance | Net difference between physical drawer count and expected tenders (`register_reconciliations`). |
| Z-Report | Finalized register batch reporting record in `pos_s02_z_reports` (24 total records). |

## 2. Bespoke Metric Formulas & Operational Thresholds

- **Cash Variance per Drawer** = `cash_drawer_counts.actual_amount` - `register_reconciliations.expected_amount`. Threshold is $0.00; network benchmark stands at -$1.00 total across 18 rows in `int_cash_variances` (average -$0.06).
- **Store s02 Average Ticket** = SUM(`pos_s02_tickets.amount`) / COUNT(`pos_s02_tickets.ticket_id`). Store s02 baseline is $9.24 over 1,006 tickets ($9,293.41 total gross).
- **Item Basket Value** = SUM(`pos_s02_ticket_items.amount`) / COUNT(`pos_s02_ticket_items.item_id`). Store s02 baseline is $4.34 over 2,209 line items ($9,596.35 total).
- **Tender Completion Rate** = SUM(`pos_s02_tenders.amount`) / COUNT(`pos_s02_tenders.tender_id`). Store s02 averages $10.22 per tender across 962 tender entries ($9,827.97 total).

## 3. Status Encodings

| Stored value | Meaning | Counts toward handover |
| --- | --- | --- |
| `CLOSED` | Register session terminated with Z-report posted (`pos_s02_z_reports`). | Yes |
| `OPEN` | Active unclosed midday register session at simulation time 2026-08-09 15:30:00. | No |
| `RECONCILED` | Cash drawer counted and matched in `register_reconciliations` (162 total rows). | Yes |
| `ZREL` | Zero-revenue loyalty release record (`view_member_zrel_count_2026_08_09`). | No |

## 4. Reporting Caveats

- `pos_s02_z_reports` covers 24 batches spanning 2026-08-01 through 2026-08-08; midday operations on 2026-08-09 remain in unbatched live status as of 15:30:00.
- Staffing schedules follow shift templates spanning 05:30 to 13:00 across 545 shift assignments and 545 time punch records.
- Store s02 tender revenue ($9,827.97) exceeds ticket totals ($9,293.41) due to non-cash tip processing and split payment lines across 962 tenders.
- Chain hardware encompasses 18 POS terminals in `registers` with 162 total register sessions across the operational window.