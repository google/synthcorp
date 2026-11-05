# Store s03 Staff Meeting Minutes - Week Ending 2026-08-28 18:00:00

## Terminology

| Term | Definition |
| --- | --- |
| Dial-In Consistency | Daily grind calibration recorded in `grinder_calibrations` (range 15.0 to 38.0 across 450 logs). |
| Shift Allocation | Scheduled barista coverage from `shift_templates` (05:30 opening to 13:00 afternoon changeover). |
| SOS (Speed of Service) | Fulfilled counter throughput represented by ticket cycle times across 2,202 `pos_s03_tickets`. |
| Work Order | Preventative or corrective equipment service logged under `maintenance_work_orders` (3 total). |

## Bespoke Metrics & Thresholds

- **Dial-in Waste Variance** = SUM(`waste_log.cost_amount`) WHERE `category = 'dial_in'` ÷ SUM(`pos_s03_ticket_items.item_price`); tracked daily via `rpt_dial_in_wastage_daily` with an alert threshold > 1.5%.
- **Average Ticket Value (SOS Gross)** = SUM(`pos_s03_tickets.ticket_total`) ÷ COUNT(`pos_s03_tickets.ticket_id`); Store s03 logged $11.77 across $25,911.57 total sales.
- **Item Multiplier Rate** = COUNT(`pos_s03_ticket_items.line_id`) ÷ COUNT(`pos_s03_tickets.ticket_id`); Store s03 achieved 2.67 items/ticket (5,876 items totaling $26,675.10, averaging $4.54).
- **Tender Reconciled Shift Delta** = SUM(`pos_s03_tenders.tender_amount`) − SUM(`pos_s03_tickets.ticket_total`); Store s03 tenders totaled $27,519.17 across 2,129 records ($1,607.60 variance from tips and non-ticket additions).

## Status Encodings & Calibration Limits

| Stored value | Meaning | Counts toward operational compliance |
| --- | --- | --- |
| `15.0` | Minimum fine-grind calibration limit in `grinder_calibrations`. | Yes |
| `38.0` | Maximum coarse-grind calibration limit in `grinder_calibrations`. | Yes |
| `05:30` | Earliest morning open shift start in `shift_templates`. | Yes |
| `13:00` | Mid-day peak transition shift template in `shift_templates`. | Yes |
| `FILTER_CHG` | Water filter maintenance recorded in `water_filter_changes` (64 network rows). | Yes |

## Reporting Caveats

- Store s03 POS register batches cover 2026-08-01 through 2026-08-27 across 54 `pos_s03_z_reports`; August 28 close-of-day data remains in `register_sessions`.
- Time punch compliance is 1:1 network-wide: 1,682 records in `shift_assignments` reconcile to exactly 1,682 in `time_punches` and `break_records`.
- Water filter replacement intervals span 2026-08-07 to 2026-08-28; do not evaluate brew pressure before August 7 against filter maintenance tables.
- Do not compute weekly store sales using `weekly_store_sales_summary` alone, as its historical window ends 2026-08-22; query `pos_s03_tickets` directly for current figures.