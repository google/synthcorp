# Store s01 Operations Review - Week Ending 2026-08-28 18:00:00

## 1. Terminology

| Term | Definition |
| --- | --- |
| Receipt Count | Completed transaction volume recorded in `weekly_store_sales_summary` (`receipt_count`). |
| Net Sales | Revenue excluding sales tax from `weekly_store_sales_summary` (`net_sales`). |
| Daily Throughput | Seven-day average of processed tickets: `receipt_count` divided by 7. |
| Effective Tax | Ratio of tax to net revenue: `tax_collected` divided by `net_sales`. |

## 2. Bespoke Metric Formulas & Thresholds

- **Weekly Sales Variance**: `(net_sales - LAG(net_sales)) / LAG(net_sales)`. Week ending 2026-08-28 grew +7.82% ($71,201.08 vs $66,034.35 for week ending 2026-08-21).
- **Daily Throughput Run-Rate**: `receipt_count / 7`. Week ending 2026-08-28 delivered 720.57 receipts/day (5,044 total), compared to 757.00 receipts/day (5,299 total) the prior week.
- **Average Spend per Receipt**: `net_sales / receipt_count`. Rose to $14.12 for week ending 2026-08-28 from $12.46 in week ending 2026-08-21 and $11.84 in week ending 2026-08-14.
- **Effective Tax Rate**: `tax_collected / net_sales`. Remained flat at 8.50% ($6,053.13 on $71,201.08 net sales).

## 3. Status and Category Encodings

| Stored Value | Meaning | Counts Toward Review |
| --- | --- | --- |
| `ZREL` | Released active loyalty member status (`view_member_zrel_count_2026_08_28`) | Yes |
| `COMP` | Managerial line courtesy discount (`rpt_shift_comp_ratio_daily`) | No |
| `VOID` | Cancelled line prior to payment settlement (`receipt_voids`) | No |
| `REFUND` | Post-tender reversal transaction (`refunds`) | No |

## 4. Reporting Caveats

- Operating window snapshot cut at simulation timestamp `2026-08-28 17:00:00`, leaving the final hour through 18:00:00 incomplete.
- Register closure records in `pos_s01_z_reports` (81 rows) end on `2026-08-27`; 2026-08-28 reflects intraday data.
- Guest satisfaction records (`zd_satisfaction_ratings`, 536 rows) capture digital Zendesk support tickets, not point-of-sale customer receipts.
- Labor hours evaluate time punches across `sched_time_clock` (1,634 rows) tied strictly to timezone `America/Los_Angeles`.