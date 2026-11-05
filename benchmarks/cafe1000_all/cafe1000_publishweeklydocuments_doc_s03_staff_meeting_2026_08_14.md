# Store s03 Staff Meeting Minutes - Week Ending 2026-08-14 18:00:00

Store s03 review for operational window 2026-08-01 through 2026-08-14 17:00:00 covering labor shift allocation, equipment calibration, and service performance.

## Terminology

| Term | Definition |
| --- | --- |
| Shift Allocation | Scheduled duty roster generated from `shift_templates` (05:30 to 13:00) mapped to `shift_assignments`. |
| Dial-In Consistency | Espresso extraction tuning logged in `grinder_calibrations` (valid range 16.0 to 38.0). |
| Maintenance Work Order | Remediation record logged in `maintenance_work_orders` for store `equipment` (120 network assets). |
| Z-Reconciliation | End-of-day register balancing balancing POS records against `pos_s03_z_reports` (26 records). |

## Metrics & Thresholds

- **Average Ticket Spend** = `pos_s03_tickets.total_amount` ÷ COUNT(`pos_s03_tickets.ticket_id`); store s03 benchmark is $10.39 across 1,056 tickets totaling $10,969.19.
- **Item Attach Rate** = COUNT(`pos_s03_ticket_items.item_id`) ÷ COUNT(`pos_s03_tickets.ticket_id`); s03 standard is 2.41 items/ticket (2,541 items totaling $11,316.85, avg $4.45).
- **Tender Completion** = SUM(`pos_s03_tenders.amount`) ÷ COUNT(`pos_s03_tenders.tender_id`); s03 achieved $11.47 across 1,015 tenders totaling $11,646.62.
- **Grinder Calibration Threshold** = `grinder_calibrations.setting` must remain strictly between 16.0 and 38.0 across all 226 logged calibrations.

## Status Encodings

| Stored value | Meaning | Counts toward service |
| --- | --- | --- |
| `COMPLETED` | Fully tendered ticket in `pos_s03_tickets` | Yes |
| `VOID` | Cancelled beverage or item from `receipt_voids` | No |
| `ACTIVE` | Operational status of store `equipment` assets | Yes |
| `MAINT_REQ` | Asset tagged under `maintenance_work_orders` (3 total orders) | No |

## Reporting Caveats

- `pos_s03_z_reports` cover 2026-08-01 through 2026-08-13; closing reconciliations for 2026-08-14 post-17:00:00 are unfinalized.
- Ticket volume (1,056) exceeds tender count (1,015) by 41 records, representing pending transactions or open counter checks.
- Water filtration logs in `water_filter_changes` (32 records) only track actions starting 2026-08-07; prior maintenance cannot be queried.
- Barista shift punches (`time_punches`) match scheduled `shift_assignments` at 852 rows across the two-week reporting block.