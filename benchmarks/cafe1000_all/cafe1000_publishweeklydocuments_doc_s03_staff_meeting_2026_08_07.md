# Store s03 Staff Meeting Minutes - Week Ending 2026-08-07 18:00:00

Store s03 weekly review covering 2026-08-01 through 2026-08-07: 479 POS tickets ($4,451.96), 1,072 line items, 458 tenders ($4,731.35), and 12 register Z-reports.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Dial-In | Espresso grinder calibration setting logged in `grinder_calibrations`; permitted range is 18.0 to 38.0. |
| Attach Rate | Count of beverage and food lines divided by total order tickets. |
| Shift Template | Fixed scheduling block defined in `shift_templates` (opening 05:30 through closing 13:00 start times). |
| Z-Report | POS end-of-day register reconciliation logged in `pos_s03_z_reports`. |

## 2. Bespoke Metrics & Thresholds

- **Average Ticket Value** = SUM(`pos_s03_tickets.ticket_total`) ÷ COUNT(`pos_s03_tickets.ticket_id`). Store s03 average was $9.29 ($4,451.96 across 479 tickets).
- **Item Attach Rate** = COUNT(`pos_s03_ticket_items.item_id`) ÷ COUNT(`pos_s03_tickets.ticket_id`). Store s03 ran at 2.24 items per ticket (1,072 items ÷ 479 tickets).
- **Tender Realization** = SUM(`pos_s03_tenders.amount`) ÷ SUM(`pos_s03_tickets.ticket_total`). Store s03 realized 1.063 ($4,731.35 tenders vs $4,451.96 ticket base).
- **Dial-In Calibration Threshold** = Grind setting value in `grinder_calibrations.setting_value`. Values must remain within the 18.0 to 38.0 operational window.

## 3. Status and Equipment Encodings

| Stored Value | Meaning | Counts Toward Operations |
| --- | --- | --- |
| `18.0` - `38.0` | Grinder calibration micron setting in `grinder_calibrations` | Yes (in tolerance) |
| `2026-08-07` | Scheduled water filter replacement in `water_filter_changes` | Yes (16 company units) |
| `MAINT_OPEN` | Active work request logged in `maintenance_work_orders` (1 total) | Yes (pending vendor) |
| `SANIT_PASS` | Daily health check logged in `sanitation_checks` (112 total) | Yes (audit compliant) |

## 4. Reporting Caveats

- `pos_s03_z_reports` records cover 2026-08-01 through 2026-08-06 (12 rows); 2026-08-07 closes after meeting adjournment.
- Speed of service evaluations only encompass the 458 completed tenders, excluding voided register drafts.
- Shift assignments adhere to 9 global templates starting between 05:30 and 13:00 across 360 scheduled time clock events.
- Equipment maintenance relies on the single open work order in `maintenance_work_orders`; general equipment baseline is 120 units.