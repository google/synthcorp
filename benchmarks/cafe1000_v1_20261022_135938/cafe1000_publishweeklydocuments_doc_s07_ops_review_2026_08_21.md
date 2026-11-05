# Store s07 Operations Review - Week Ending 2026-08-21 18:00:00

Review period spans three fiscal weeks (2026-08-01 through 2026-08-21). Store s07 POS register activity totals 1,688 tickets ($18,233.88 gross) across 40 Z-reports.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Throughput | Count of finalized POS receipts (`receipt_count`) per operational week. |
| Net Sales | Revenue sum (`net_sales`) excluding sales tax (`tax_collected`). |
| Sales Variance | Percentage change in weekly `net_sales` versus prior week baseline. |
| Guest Satisfaction | Ticket satisfaction rating recorded in `zd_satisfaction_ratings` (408 network rows). |

## 2. Bespoke Metric Formulas & Operational Results

- **Weekly Throughput**: SUM(`receipt_count`) from `weekly_store_sales_summary`. Store s07 / network delivered 5,137 (Wk 1), 5,124 (Wk 2), and 5,299 (Wk 3) receipts.
- **Net Sales Variance**: (`net_sales` current week - `net_sales` prior week) / `net_sales` prior week. Wk 2 variance was +27.22% ($60,665.80 vs $47,685.81); Wk 3 variance was +8.85% ($66,034.35 vs $60,665.80).
- **Tax Collection Rate**: `tax_collected` / `net_sales`. Fixed statutory rate of 8.50% applies across all weeks ($4,056.15 / $47,685.81; $5,157.82 / $60,665.80; $5,614.02 / $66,034.35).
- **Average Ticket Size**: `net_sales` / `receipt_count`. Reached $9.28 (2026-08-01 to 2026-08-07), $11.84 (2026-08-08 to 2026-08-14), and $12.46 (2026-08-15 to 2026-08-21).

## 3. Status Code Encodings

| Stored value | Meaning | Included in Performance Metrics |
| --- | --- | --- |
| `completed` | Settled tender transaction in `pos_s07_tenders` (1,628 rows, $19,409.19). | Yes |
| `void` | Voided POS ticket in `receipt_voids` (316 rows network, 283 raw). | No |
| `refund` | Post-tender reversal in `refunds` (40 rows, $264.00 gross). | Deducted from Net Sales |
| `ZREL` | Loyalty status code tracked in daily flash audit views (`view_member_zrel_count_*`). | Informational |

## 4. Reporting Caveats

- Store s07 raw register items (`pos_s07_ticket_items`) total 4,141 lines ($18,752.75) against 1,688 tickets; modifier lines post to `pos_modifiers_raw` and must not be double counted.
- Third-party delivery aggregators settle separately: DoorDash (`dd_payouts`: 24 rows, $42,500.00) and UberEats (`ue_settlements`: 24 rows, $30,900.00) do not report through in-store POS tenders.
- Labor hours derived from `int_labor_hours` (88 rows, 5,508.00 hours) cover only up to 2026-08-19; subsequent hours require raw `sched_time_clock` integration.
- CS escalations (`cs_escalations`: 487 rows) and goodwill credits (`goodwill_credits`: 316 rows, $3,197.50) map to central support, not store-level P&L deductions.