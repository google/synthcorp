# Store s01 Shift Handover Reference Note

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | Operational period logged in `register_sessions` (402 rows, 2026-08-01 to 2026-08-22). |
| Cash Drawer Count | Cash drawer audit logged in `cash_drawer_counts` (396 rows, 2026-08-01 to 2026-08-22). |
| Register Reconciliation | Daily drawer balancing against tenders in `register_reconciliations` (396 rows). |
| Z-Report | Final register batch closure report stored in `pos_s01_z_reports` (63 rows, 2026-08-01 to 2026-08-21). |

## 2. Bespoke Metrics & Thresholds

- **Store s01 Average Ticket** = SUM(`amount`) ÷ COUNT(`ticket_id`) from `pos_s01_tickets`; baseline is $11.11 across 2,737 tickets ($30,402.94 gross).
- **Store s01 Item Attachment** = COUNT(`item_id`) ÷ COUNT(`ticket_id`) using `pos_s01_ticket_items` and `pos_s01_tickets`; baseline is 2.52 items/ticket (6,910 items, $31,312.50 gross).
- **Store s01 Average Tender** = SUM(`amount`) ÷ COUNT(`tender_id`) from `pos_s01_tenders`; tracks at $12.21 across 2,655 tenders ($32,430.36 gross).
- **Cash Variance Alert** = SUM(`variance_amount`) from `int_cash_variances`; alert triggers when non-zero; network aggregate is -$18.00 across 252 sessions.

## 3. Shift and Status Encodings

| Stored value | Meaning | Counts toward labor / sales |
| --- | --- | --- |
| `05:30` | Earliest morning shift template start in `shift_templates` (9 templates). | Yes |
| `13:00` | Midday handover shift template start in `shift_templates`. | Yes |
| `ZREL` | Loyalty status code tracked in `member_zrel_count_2026_08_22`. | Yes |

## 4. Reporting Caveats

- As of simulation timestamp 2026-08-22 15:30:00, Store s01 Z-reports in `pos_s01_z_reports` run through 2026-08-21; midday 2026-08-22 remains unclosed.
- All store hours and shifts evaluate under `America/Los_Angeles` (`stores`, `sched_locations`).
- Staffing coverage is tracked through 1,349 rows each in `shift_assignments`, `time_punches`, and `break_records` (2026-08-01 to 2026-08-22).
- Midday register exceptions evaluate against network totals: 330 `receipt_voids` and 40 `refunds` totaling $264.00.