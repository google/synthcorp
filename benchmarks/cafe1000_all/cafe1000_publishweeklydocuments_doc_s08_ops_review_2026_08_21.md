# Store s08 Operations Review - Week Ending 2026-08-21 18:00:00

## 1. Terminology

| Term | Definition |
| --- | --- |
| Net Sales | POS register sales excluding tax (`receipts.net_sales`). |
| Throughput | Total closed transactions processed per operating period (`receipt_count`). |
| Labor Hour Variance | Clocked punch duration (`time_punches`) minus scheduled shift hours (`shift_assignments`). |
| Guest Satisfaction | Average score across rating records in `customer_surveys` and `survey_responses`. |

## 2. Metrics & Formulas

- **Sales Variance %** = (`net_sales` - LAG(`net_sales`)) / LAG(`net_sales`); Week ending 2026-08-21 posted +8.85% ($66,034.35 vs $60,665.80).
- **Average Ticket** = `net_sales` / `receipt_count`; store s08 local raw tickets average $10.76 ($19,621.89 across 1,823 rows in `pos_s08_tickets`).
- **Throughput Volume** = SUM(`receipt_count`); store s08 recorded 5,299 (week ending 2026-08-21), 5,124 (2026-08-14), and 5,137 (2026-08-07).
- **Effective Tax Rate** = `tax_collected` / `net_sales`; benchmark is 8.50% ($5,614.02 on $66,034.35 net sales).

## 3. Status Encodings

| Stored Value | Meaning | Counts |
| --- | --- | --- |
| `completed` | Settled ticket in register exports | Yes |
| `void` | Line or ticket void recorded in `receipt_voids` | No |
| `refund` | Returned transaction recorded in `refunds` | No |
| `ZREL` | Active loyalty account state in member audits | Yes |

## 4. Reporting Caveats

- Week ending 2026-08-21 reflects records up to 18:00:00; local register end-of-day balances (`pos_s08_z_reports`, 40 rows) close through 2026-08-20.
- Raw store table `pos_s08_tickets` captures 1,823 in-store tickets, whereas weekly store review metrics reflect aggregated multi-channel totals (5,299 receipts).
- Survey scoring requires joining `customer_surveys` (24 rows) with `survey_responses` (144 rows); non-responded sends contain no score.
- Actual labor hours aggregate `time_punches` (1,295 rows) and exclude unapproved requests in `time_off_requests`.