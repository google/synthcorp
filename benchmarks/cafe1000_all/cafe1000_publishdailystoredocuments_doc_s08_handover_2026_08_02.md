# Store s08 Shift Handover Reference Note

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | Shift drawer event in `register_sessions`, balanced in `register_reconciliations`. |
| Z-Report | POS terminal closure record stored in `pos_s08_z_reports` (2 records for 2026-08-01). |
| Handover Interval | Midday operational transfer covering `shift_assignments` and drawer balances. |
| Food Safety Summary | Midday sanitation check logged in `view_food_safety_log_summary_2026_08_02`. |

## 2. Metric Formulas & Thresholds

- **Tender Balance Variance** = SUM(`pos_s08_tenders.amount`) − SUM(`pos_s08_tickets.total_amount`); Store s08 baseline evaluates 82 tenders ($837.65) against 83 tickets ($772.03).
- **Item Attach Rate** = COUNT(`pos_s08_ticket_items.item_id`) ÷ COUNT(`pos_s08_tickets.ticket_id`); Store s08 baseline is 2.23 (185 line items across 83 tickets).
- **Average Ticket Amount** = SUM(`pos_s08_tickets.total_amount`) ÷ COUNT(`pos_s08_tickets.ticket_id`); Store s08 baseline is $9.30 ($772.03 gross total).
- **Grinder Calibration Threshold** = Read from `grinder_calibrations.setting_value`; acceptable tolerance ranges between 18.0 and 35.0.

## 3. Status Encodings

| Stored Value | Meaning | Included in Shift Settlement |
| --- | --- | --- |
| `OPEN` | Active drawer session in `register_sessions`. | No |
| `CLOSED` | Balanced session linked to `cash_drawer_counts` and `pos_s08_z_reports`. | Yes |
| `RECONCILED` | Finalized drawer variance in `register_reconciliations` (36 chain rows). | Yes |
| `VOID` | Cancelled order line logged in `pos_voids_raw` (13 raw rows). | No |

## 4. Reporting Caveats

- Operating timestamps follow `America/Los_Angeles`; morning shift template spans 05:30 to 13:00 prior to the 2026-08-02 15:30:00 simulation cutoff.
- `pos_s08_z_reports` holds 2 completed reports for 2026-08-01; 2026-08-02 midday shift figures remain unclosed in raw tables (`pos_s08_tickets`: 83 rows).
- Midday food safety checks generated 1 summary row in `view_food_safety_log_summary_2026_08_02`, compared to 2 rows on 2026-08-01.
- Table `refunds` contains 0 rows; all daytime order cancellations must be queried via `receipt_voids` (31 rows) or `pos_voids_raw`.