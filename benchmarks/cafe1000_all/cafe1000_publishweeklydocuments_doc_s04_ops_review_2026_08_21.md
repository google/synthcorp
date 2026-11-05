# Store s04 Operations Review - Week Ending 2026-08-21 18:00:00

## Terminology

| Term | Definition |
| --- | --- |
| Daily Throughput | Completed transaction count per business date in `receipts`. |
| Sales Variance | Difference between period `net_sales` and prior period `net_sales`. |
| Excursion | Food safety temp deviation outside standard parameters in `temperature_readings`. |
| Labor Productivity | Ratio of store `net_sales` to logged work duration from `int_labor_hours`. |

## Metrics and Thresholds

- **Weekly Sales Variance** = `net_sales` (current week) − `net_sales` (prior week); week ending 2026-08-21 reached $66,034.35 vs $60,665.80 prior (+8.85%).
- **Average Ticket** = `net_sales` ÷ `receipt_count`; ran at $12.46 for 2026-08-21 (5,299 receipts), $11.84 for 2026-08-14 (5,124 receipts), and $9.28 for 2026-08-07 (5,137 receipts).
- **Tax Realization Rate** = `tax_collected` ÷ `net_sales`; evaluated at exactly 8.50% ($5,614.02 tax on $66,034.35 sales).
- **Food Safety Audit Standard** = COUNT(`sanitation_checks`) + COUNT(`temperature_readings`); daily checklist requires >= 2 daily log batches.

## Status Encodings

| Stored Value | Meaning | Counts Toward Review |
| --- | --- | --- |
| `PAID` | Settled transaction tender in `pos_s04_tenders` | Yes |
| `ZREL` | Zero-amount loyalty redemption item | No |
| `VOID` | Cancelled line item recorded in `receipt_voids` | No |
| `REFUND` | Reversal recorded in `refunds` table | No |

## Reporting Caveats

- `pos_s04_tickets` contains 1,676 local counter tickets ($18,321.95 gross, avg $10.93 ticket) through 2026-08-20; remaining week volume originates from unified omnichannel streams.
- `view_food_safety_log_summary` logged 0 records on 2026-08-07, 2026-08-13, 2026-08-15, and 2026-08-20, requiring manual compliance backfill.
- Local POS registers generated 40 `pos_s04_z_reports` between 2026-08-01 and 2026-08-20.
- All timestamps align to timezone `America/Los_Angeles`; operational reviews truncate at the 18:00:00 Friday boundary.