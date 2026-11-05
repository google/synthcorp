# Store s07 Shift Handover Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | Active POS checkout drawer state in `register_sessions` (378 network records). |
| Z-Report | POS terminal daily closing balance record stored in `pos_s07_z_reports` (40 records). |
| Handover Window | Transition between morning (`05:30`) and afternoon (`13:00`) shift templates. |
| Dial-in Wastage | Espresso calibration logged in `grinder_calibrations` (operational range 15.0 to 38.0). |

## 2. Bespoke Metrics & Thresholds

- **Average Ticket** = SUM(`pos_s07_tickets.amount`) ÷ COUNT(`ticket_id`). Store s07 baseline is $10.80 across 1,688 tickets ($18,233.88 gross).
- **Item Attach Rate** = COUNT(`pos_s07_ticket_items.item_id`) ÷ COUNT(`pos_s07_tickets.ticket_id`). Store s07 baseline is 2.45 items per ticket (4,141 items totaling $18,752.75).
- **Tender Capture Rate** = SUM(`pos_s07_tenders.amount`) ÷ COUNT(`pos_s07_tenders.tender_id`). Store s07 baseline is $11.92 across 1,628 tenders ($19,409.19 gross).
- **Cash Variance Tolerance** = ABS(`counted_amount` − `expected_amount`) in `cash_drawer_counts`. Flag when non-zero; network aggregate is -$18.00 across 234 records in `int_cash_variances`.

## 3. Status Encodings

| Stored value | Meaning | Counts toward shift totals |
| --- | --- | --- |
| `ZREL` | Register release verified; loyalty scan/member reconciled. | Yes |
| `OPEN` | Active drawer session initiated during morning opening. | Yes |
| `CLOSED` | Completed register session reconciled in `register_reconciliations`. | Yes |
| `RECON` | Drawer cash count balanced against `pos_s07_tenders`. | Yes |

## 4. Reporting Caveats

- Operating hours and shift timestamps for Store s07 evaluate strictly in `America/Los_Angeles`.
- The operational database snapshot is `2026-08-21 15:30:00`; `pos_s07_z_reports` contains 40 finalized reports through `2026-08-20`, meaning August 21 midday numbers reflect open register sessions.
- Staff coverage for Store s07 draws from 1,295 network `shift_assignments`, `time_punches`, and `break_records` under shift templates spanning `05:30` to `13:00`.
- Food safety midday inspection on `2026-08-21` contains exactly 2 summary records in `view_food_safety_log_summary_2026_08_21`.