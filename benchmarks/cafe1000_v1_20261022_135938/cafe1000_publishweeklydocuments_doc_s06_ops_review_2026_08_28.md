# Store s06 Operations Review - Week Ending 2026-08-28 18:00:00

## 1. Operational Terminology

| Term | Definition |
| --- | --- |
| Throughput | Count of customer purchase events represented by `receipt_count` in weekly summaries. |
| Net Sales | Revenue realized after discounting and prior to tax, recorded in `net_sales`. |
| Cold Chain Audit | Logged temperature measurements across refrigeration assets stored in `temperature_readings`. |
| Labor Allocation | Store-level shift records captured in `daily_labor_summary` and `sched_time_clock`. |

## 2. Metric Formulas and Thresholds

- **Average Ticket Value** = SUM(`net_sales`) / SUM(`receipt_count`); week ending 2026-08-28 is $14.12 ($71,201.08 / 5,044), up from $9.28 ($47,685.81 / 5,137) on week ending 2026-08-07.
- **Sales Week-over-Week Variance** = (`net_sales` − LAG(`net_sales`)) / LAG(`net_sales`); current week is +7.82% ($71,201.08 vs $66,034.35).
- **Effective Tax Rate** = SUM(`tax_collected`) / SUM(`net_sales`); maintains parity at 8.50% ($6,053.13 on $71,201.08).
- **Refrigeration Alert Threshold** = Temperature readings outside target range flagged in `iot_alerts` (56 system alerts across 13,440 `iot_readings`).

## 3. Status and Category Encodings

| Stored Value | Meaning | Counts Toward Volume |
| --- | --- | --- |
| `COMPLETED` | Fully tendered transaction in `receipts` (22,399 records). | Yes |
| `VOID` | Cancelled ticket at register, logged in `receipt_voids` (414 records). | No |
| `REFUND` | Reversal line entry, tracked in `refunds` (48 records, $352.00 total). | No |
| `ZREL` | Zero-redemption loyalty status verified daily via `member_zrel_count_2026_08_28`. | No |

## 4. Reporting Caveats

- Store table `pos_s06_tickets` contains 2,240 records ($26,491.22) through 2026-08-27; final multi-channel weekly aggregates include downstream batches through 2026-08-28 18:00:00.
- 4-week sales expanded from $47,685.81 to $71,201.08 while volume slightly compressed from 5,137 to 5,044 receipts, indicating average spend growth rather than footfall increase.
- Walk-in refrigeration data spans 1,793 manual `temperature_readings` and automated `iot_readings`; equipment logs follow America/Los_Angeles store timestamps.
- Labor totals draw from 1,634 time clock records in `sched_time_clock` mapped to `daily_labor_summary` (28 store-day aggregate rows).