# Store s01 Shift Handover Reference

Midday operational state for Store s01 as of 2026-08-20 15:30:00 (America/Los_Angeles timezone).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | Continuous terminal operating period tracked in `register_sessions` (360 network rows, 2026-08-01 to 2026-08-20). |
| Z-Report | POS end-of-session settlement reading in `pos_s01_z_reports` (57 store runs through 2026-08-19). |
| Drawer Count | Physical cash audit recorded in `cash_drawer_counts` paired with `register_reconciliations`. |
| Shift Template | Predefined labor schedule band spanning 05:30 opening to 13:00 midday handover across 9 templates. |

## 2. Handover Metrics and Formulas

- **Cash Variance** = `cash_drawer_counts.actual_amount` − `cash_drawer_counts.expected_amount`; tracked network-wide in `int_cash_variances` (216 rows totaling -$26.00, averaging -$0.12).
- **Average Ticket Amount** = SUM(`pos_s01_tickets.total_amount`) ÷ COUNT(`pos_s01_tickets.ticket_id`); Store s01 lifetime volume is 2,448 tickets totaling $26,479.66 ($10.82 average).
- **Line Item Average** = SUM(`pos_s01_ticket_items.line_total`) ÷ COUNT(`pos_s01_ticket_items.item_id`); Store s01 volume is 6,032 lines totaling $27,265.80 ($4.52 average).
- **Tender Coverage** = SUM(`pos_s01_tenders.amount`) ÷ COUNT(`pos_s01_tenders.tender_id`); Store s01 settled 2,372 tenders totaling $28,220.89 ($11.90 average).

## 3. Register & Shift Status Encodings

| Stored Value | Meaning | Counts Toward Coverage |
| --- | --- | --- |
| `OPEN` | Active register session accepting sales | Yes |
| `CLOSED` | Balanced and closed session with Z-report generated | No |
| `RECONCILED` | Matched session verified against `cash_drawer_counts` | No |
| `ASSIGNED` | Scheduled staff member in `shift_assignments` (1,233 rows) | Yes |

## 4. Reporting Caveats

- As of simulation timestamp 2026-08-20 15:30:00, midday s01 sessions remain open; `pos_s01_z_reports` contains 57 completed batches stopping at 2026-08-19.
- Staffing logs link 1,233 records across `shift_assignments`, `time_punches`, and `break_records` across 112 active employees.
- Store s01 tickets exclude food safety logs for 2026-08-20 (`view_food_safety_log_summary_2026_08_20` has 0 rows).
- Total system register fleet is 18 hardware terminals across 26 properties; do not map unassigned terminal configurations to active s01 drawer balances.