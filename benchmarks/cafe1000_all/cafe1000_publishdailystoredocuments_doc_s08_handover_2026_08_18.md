# Store s08 Shift Handover Reference Note

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | Terminal drawer shift lifecycle in `register_sessions`, balanced via `cash_drawer_counts` and `register_reconciliations`. |
| Z-Report | POS terminal end-of-day register settlement record stored in `pos_s08_z_reports` (34 runs through 2026-08-17). |
| Shift Assignment | Scheduled personnel coverage block in `shift_assignments` matching actual attendance in `time_punches`. |
| Midday Cutoff | Shift transition checkpoint at simulation timestamp 2026-08-18 15:30:00 PST. |

## 2. Bespoke Metrics

- **Average Ticket Value** = SUM(`pos_s08_tickets.gross_amount`) ÷ COUNT(`pos_s08_tickets.ticket_id`). Store s08 realized metric is $10.48 across 1,527 tickets ($16,002.27 gross).
- **Item Price Average** = SUM(`pos_s08_ticket_items.line_amount`) ÷ COUNT(`pos_s08_ticket_items.item_id`). Tracks at $4.48 across 3,686 items ($16,505.20 gross).
- **Tender Settle Average** = SUM(`pos_s08_tenders.tender_amount`) ÷ COUNT(`pos_s08_tenders.tender_id`). Runs at $11.59 across 1,476 records ($17,113.32 total).
- **Drawer Balancing Variance** = `cash_drawer_counts.actual_amount` − `register_reconciliations.expected_amount`. Variance threshold is ±$5.00 before supervisor escalation.

## 3. Status Encodings

| Stored Value | Meaning | Counts Toward Sales |
| --- | --- | --- |
| `OPEN` | Active register session operating during current shift. | Yes |
| `CLOSED` | Balanced register session closed upon shift completion. | Yes |
| `RECONCILED` | Register totals matched against `pos_s08_tenders` tender totals. | Yes |
| `VOID` | Cancelled receipt transaction or line; zero financial contribution. | No |

## 4. Reporting Caveats

- Shift handover cuts off at 2026-08-18 15:30:00 (`America/Los_Angeles`); transactions after 15:30:00 attribute to the closing crew.
- `pos_s08_z_reports` contains 34 batches running 2026-08-01 through 2026-08-17; the 2026-08-18 midday shift operates under open drawer status.
- Store-specific tables `hourly_traffic_s08_wk1` through `hourly_traffic_s08_wk4` contain 0 rows; query `int_hourly_store_sales` or raw tickets directly.
- On-duty midday food safety compliance is tracked via `view_food_safety_log_summary_2026_08_18`, which records exactly 1 completed inspection row.