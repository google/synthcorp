# Store s03 Shift Handover Reference Note

## Terminology

| Term | Definition |
| --- | --- |
| Register Session | An active drawer period in `register_sessions` tied to one POS terminal config. |
| Z-Report | Closed drawer accounting batch recorded in `pos_s03_z_reports` (24 runs logged). |
| Shift Assignment | Scheduled partner shift from `shift_assignments` paired 1:1 with `time_punches` and `break_records`. |
| Cash Variance | Discrepancy between tender receipt values and counted currency logged in `int_cash_variances`. |

## Metric Formulas and Thresholds

- **Average Ticket** = SUM(`pos_s03_tickets.total_amount`) ÷ COUNT(`pos_s03_tickets.ticket_id`). Store s03 benchmark is $10.33 across 974 tickets ($10,061.12 gross).
- **Basket Line Depth** = COUNT(`pos_s03_ticket_items.item_id`) ÷ COUNT(`pos_s03_tickets.ticket_id`). Store s03 standard is 2.41 items/ticket (2,343 items, $10,377.30 gross).
- **Tender Collection Yield** = SUM(`pos_s03_tenders.amount`) ÷ COUNT(`pos_s03_tenders.tender_id`). Store s03 average is $11.40 across 935 tenders ($10,661.35 total).
- **Drawer Tolerance Threshold** = Absolute difference between `cash_drawer_counts` and system tenders. Network variance across 90 audit rows is -$11.00 (mean -$0.12); store variances exceeding ±$5.00 require escalation.

## Status Encodings

| Stored Value | Meaning | Counts Toward Handover |
| --- | --- | --- |
| `OPEN` | Active register session currently processing live receipts. | No |
| `CLOSED` | Shift ended; cash count recorded in `cash_drawer_counts`. | Yes |
| `RECONCILED` | Terminal balanced against `pos_s03_z_reports` in `register_reconciliations`. | Yes |
| `DISCREPANT` | Unbalanced cash drawer flagged for manager review. | Yes |

## Reporting Caveats

- `pos_s03_z_reports` covers 24 records from 2026-08-01 through 2026-08-12; midday sessions for 2026-08-13 remain open as of simulation timestamp 2026-08-13 15:30:00.
- Staffing shifts span opening template 05:30 to midday changeover 13:00 (`shift_templates`); network labor tracks 791 `shift_assignments`, 791 `time_punches`, and 791 `break_records`.
- `view_food_safety_log_summary_2026_08_13` contains 0 rows; midday health inspections must query `sanitation_checks` directly (208 network records).
- Tables `hourly_traffic_s03_wk1` through `hourly_traffic_s03_wk4` contain 0 rows; s03 hourly footfall must be sourced from `int_hourly_store_sales`.