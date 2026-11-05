# Store s02 Operations Review - Week Ending 2026-08-14 18:00:00

## 1. Terminology

| Term | Definition |
| --- | --- |
| Daily Throughput | Volume of closed guest orders logged in `receipt_count` across the store operating window. |
| Net Sales | Revenue excluding tax, stored in `net_sales` ($60,665.80 for current week; $47,685.81 prior week). |
| Sales Variance | Week-over-week dollar and percentage change in `net_sales` between consecutive reporting cycles. |
| Labor Hours | Total shift duration aggregated from `fct_time_punches` into `int_labor_hours`. |

## 2. Bespoke Metrics & Formulas

- **Sales Variance ($)** = Current `net_sales` ($60,665.80) − Prior `net_sales` ($47,685.81) = +$12,979.99 (+27.22%).
- **Average Ticket** = `net_sales` ÷ `receipt_count`. Current: $60,665.80 ÷ 5,124 = $11.84; prior: $47,685.81 ÷ 5,137 = $9.28.
- **Effective Tax Rate** = `tax_collected` ÷ `net_sales`. Current: $5,157.82 ÷ $60,665.80 = 8.50%; prior: $4,056.15 ÷ $47,685.81 = 8.51%.
- **POS Local Ticket Volume** = Sum of store counter orders stored in `pos_s02_tickets` (1,635 rows, $16,443.08 gross).

## 3. Status Encodings

| Stored value | Meaning | Counts toward throughput |
| --- | --- | --- |
| `completed` | Successfully settled guest receipt | Yes |
| `ZREL` | Standard release status in `view_member_zrel_count_2026_08_14` | Yes |
| `refunded` | Settled register refund in `refunds` table | No |
| `voided` | Cancelled order line in `receipt_voids` | No |

## 4. Reporting Caveats

- Simulation timestamp is 2026-08-14 17:00:00; activity between 17:00:00 and 18:00:00 is omitted from week ending totals.
- Table `pos_s02_z_reports` contains 39 rows with the latest record on 2026-08-13; final Friday reconciliation is unposted.
- Survey response rate cannot be isolated for s02: `view_survey_recipients_and_rate_2026_08_14` contains 0 rows.
- Store table `pos_s02_tickets` covers 1,635 physical counter tickets, whereas `receipt_count` aggregates 5,124 omni-channel transactions.