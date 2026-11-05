# Store s03 Staff Meeting Minutes - Week Ending 2026-08-21 18:00:00

## 1. Terminology

| Term | Definition |
| --- | --- |
| Dial-in | Espresso calibration reading recorded in `grinder_calibrations`, bounded between 15.0s and 38.0s. |
| Shift Allocation | Scheduled staff deployment from `shift_templates` spanning start times between 05:30 and 13:00. |
| Z-Report | POS terminal end-of-day register reconciliation record stored in `pos_s03_z_reports`. |
| Speed of Service | Interval from order entry in `pos_s03_tickets` to tender settlement in `pos_s03_tenders`. |

## 2. Bespoke Metrics & Thresholds

- **Average Ticket Value** = SUM(`pos_s03_tickets.gross_amount`) ÷ COUNT(`pos_s03_tickets.ticket_id`); baseline is $10.91 across 1,634 tickets ($17,823.30 total).
- **Average Item Revenue** = SUM(`pos_s03_ticket_items.amount`) ÷ COUNT(`pos_s03_ticket_items.item_id`); target is $4.50 across 4,075 sold items ($18,334.65 total).
- **Average Tender Settlement** = SUM(`pos_s03_tenders.amount`) ÷ COUNT(`pos_s03_tenders.tender_id`); baseline is $12.02 across 1,573 payments ($18,907.19 total).
- **Dial-In Extraction Threshold** = Recorded value in `grinder_calibrations.calibration_value`; must remain within the 15.0 to 38.0 second window.

## 3. Status Encodings

| Stored value | Meaning | Counts toward service metrics |
| --- | --- | --- |
| `CLOSED` | Finalized register session backed by verified Z-report (40 reports logged). | Yes |
| `ACTIVE_L2` | Certified barista shift assignment deployed during peak speed-of-service periods. | Yes |
| `ZREL` | Processed zero-revenue or loyalty-scanned member transaction receipt. | Yes |
| `MAINT_PEND` | Open equipment work order logged for vendor maintenance review. | No |

## 4. Reporting Caveats

- `pos_s03_z_reports` contains 40 rows ending 2026-08-20; business close for 2026-08-21 is incomplete at simulation timestamp 2026-08-21 17:00:00.
- All store timestamps evaluate under timezone `America/Los_Angeles`.
- Equipment maintenance tracks 48 water filter change cycles executed between 2026-08-07 and 2026-08-21.
- Service aggregates exclude store voids and 40 network refund records totaling $264.00.