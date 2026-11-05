# Region 3 Weekly Performance Review - Week Ending 2026-08-07 18:00:00

## Terminology

| Term | Definition |
| --- | --- |
| Sales Pacing | Cumulative gross receipts tracked against weekly target pacing from 2026-08-01 through 2026-08-07. |
| District Labor Target | Scheduled labor hours matched against actual hours clocked in `sched_time_clock`. |
| Audit Compliance | Percentage of daily sales reports filed across all 12 franchise territories (`franchise_territories`). |

## Bespoke Metric Formulas & Targets

- **Store Sales Pacing** = SUM(`receipts.gross_amount`) ÷ target; evaluated against 5,320 receipts totaling $48,729.75 across corporate stores.
- **Franchise Daily Revenue** = SUM(`franchise_daily_sales_reports.gross_amount`); benchmarked across 72 reports ($4,096.00 total, average $56.89 per report).
- **Net Register Collections** = SUM(`receipt_payments.payment_amount`) − SUM(`refunds.refund_amount`); reads 5,111 payment records ($51,739.51) less 8 refund rows ($24.00).
- **Labor Hours Realization** = COUNT(`sched_time_clock.punch_id`) ÷ COUNT(`sched_shifts.shift_id`); benchmarked against 360 recorded time clock sessions and 360 scheduled shifts.

## Status Encodings

| Stored value | Meaning | Counts toward review |
| --- | --- | --- |
| `America/Los_Angeles` | Store operational timezone across 20 records in `stores` and `sched_locations`. | Yes |
| `COMPLETED` | Fully tendered register transaction across 5,320 rows in `receipts`. | Yes |
| `VOID` | Cancelled line or register action; 106 rows in `receipt_voids` (85 in `pos_voids_raw`). | No |
| `REFUND` | Reversed retail payment; 8 rows in `refunds` totaling $24.00. | No |

## Reporting Caveats

- `store_audits`, `store_audit_items`, and `labor_targets` contain 0 rows; compliance scoring relies strictly on `view_weekly_franchise_compliance_2026_08_07` (72 rows).
- Operational data window for `franchise_daily_sales_reports` covers 2026-08-01 to 2026-08-06; reporting for 2026-08-07 closes at the 18:00:00 cutoff.
- Corporate POS detail logs exist only for 8 locations (`pos_s01_tickets` through `pos_s08_tickets`); 12 partner units log via franchisee daily sales tables (`fr_f01` to `fr_f12`).
- District labor summaries in `labor_daily_summary_by_store` reflect 8 records isolated to 2026-08-07.