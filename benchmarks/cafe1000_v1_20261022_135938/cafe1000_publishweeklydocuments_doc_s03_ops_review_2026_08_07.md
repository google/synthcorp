# Store s03 Operations Review - Week Ending 2026-08-07 18:00:00

Review period 2026-08-01 through 2026-08-07. Network baseline includes 5,137 receipts, $47,685.81 net sales, and $4,056.15 tax collected. Store s03 recorded 479 POS tickets ($4,451.96 gross), 1,072 ticket items ($4,580.00), 458 tenders ($4,731.35), and 12 Z-reports.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | Operational shift per terminal mapped in `register_sessions` (126 network rows). |
| POS Ticket | Individual customer register transaction recorded in `pos_s03_tickets`. |
| Tender Record | Completed tender line in `pos_s03_tenders`; reconciles against cash drawer and settlement runs. |
| Z-Report | Final end-of-day register balancing report in `pos_s03_z_reports`. |

## 2. Operational Metric Formulas

- **Net Sales Variance** = `receipts.net_sales` − SUM(`pos_s03_tickets.total_amount`). Network net sales benchmark is $47,685.81 across 5,137 completed receipts.
- **Store Average Ticket** = SUM(`pos_s03_tickets.total_amount`) ÷ COUNT(`pos_s03_tickets.ticket_id`). Store s03 evaluated at $9.29 ($4,451.96 across 479 tickets).
- **Scheduled Labor Adherence** = COUNT(`sched_time_clock.clock_id`) ÷ COUNT(`sched_shifts.shift_id`) across 360 scheduled store shifts.
- **Grinder Calibration Drift** = Current calibration point minus baseline target; allowable band spans 18.0 to 38.0 based on `grinder_calibrations`.

## 3. Register Reconciliation & Audit Encodings

| Stored Value | Meaning | Counts Toward Sales |
| --- | --- | --- |
| `pos_s03_tickets` | Standard counter/POS sale tickets (479 rows, $4,451.96). | Yes |
| `pos_s03_tenders` | Processed payment records (458 rows, $4,731.35). | Yes |
| `receipt_voids` | Cancelled or voided ticket events (106 network rows). | No |
| `refunds` | Counter returns and reversals (8 network rows, $24.00 total). | No |

## 4. Reporting Caveats

- Store s03 raw POS tickets log through 2026-08-06 in `pos_s03_z_reports` (12 rows); full-week summary table `daily_sales_summary` covers 2026-08-01 to 2026-08-07.
- Only 1 open equipment maintenance work order exists enterprise-wide (`maintenance_work_orders` = 1); unflagged equipment downtime is not captured in shift logs.
- Online orders (1,499 network orders, $12,639.25) and third-party deliveries (383 DoorDash, 373 UberEats) reconcile centrally via delivery partner tables, not raw store POS tables.
- Time punches (`time_punches` = 417) exceed scheduled time clock events (`sched_time_clock` = 360); unscheduled coverage hours must be filtered by `shift_assignments`.