# Store s06 Operations Review - Week Ending 2026-08-07 18:00:00

## Terminology

| Term | Definition |
| --- | --- |
| Throughput | Count of registered sale transactions completed at store registers (`pos_s06_tickets`). |
| Sales Variance | Difference between ticketed sales totals and registered tender amounts (`pos_s06_tenders`). |
| Walk-in Monitoring | Refrigeration temperature compliance tracking recorded in `temperature_readings` and `iot_readings`. |
| Labor Utilization | Tracked clock-in time and break intervals recorded via `sched_time_clock` and `sched_breaks`. |

## Bespoke Metric Formulas and Thresholds

- **Store Throughput Volume**: COUNT(`pos_s06_tickets.ticket_id`); store s06 executed 465 tickets across 2026-08-01 through 2026-08-06 averaging $8.99 per ticket (gross amount $4,179.98; 999 items totaling $4,326.25).
- **Store Tender Discrepancy**: SUM(`pos_s06_tenders.amount`) ($4,430.68 across 447 tenders) − SUM(`pos_s06_tickets.total_amount`) ($4,179.98); alert triggered when absolute variance exceeds $0.00.
- **Walk-in Cooler Temperature Excursion**: COUNT(`temperature_readings.id`) flagged outside food safety thresholds; chain logged 448 temperature readings, 3,360 IoT readings, 14 IoT alerts, and 0 temperature excursions.
- **Labor Scheduled vs Actual Clock**: COUNT(`sched_time_clock.id`) against shift records; store system recorded 360 clock events and 360 break events, mapping to 7 records in `daily_labor_summary`.

## Reporting Caveats

- Raw ticket data for store s06 (`pos_s06_tickets`, `pos_s06_z_reports`) covers 2026-08-01 through 2026-08-06; transactions for 2026-08-07 remain unbatched as of simulation timestamp 2026-08-07 17:00:00.
- The weekly performance summary across all operating units spans 2026-08-01 to 2026-08-07 with 5,137 receipts, $47,685.81 net sales, and $4,056.15 tax collected, distinct from total staged receipts (5,320 rows, $48,729.75).
- `view_food_safety_log_summary_2026_08_07` contains 0 rows; analysts querying final-day refrigeration stability must query `iot_readings` directly.
- Register closure auditing for store s06 is bounded to 12 rows in `pos_s06_z_reports`, reflecting incomplete closing batches for 2026-08-07.