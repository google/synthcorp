# Store s02 Operations Review - Week Ending 2026-08-28 18:00:00

Operational baseline for store s02 across four rolling weekly reporting periods ending 2026-08-28 18:00:00 (America/Los_Angeles).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Throughput | Total completed sales transactions, counted as `receipt_count`. |
| Net Sales | Revenue excluding tax, sourced directly from `net_sales`. |
| Tax Collected | Sales tax amount recorded in `tax_collected`. |
| Z-Report | POS end-of-day reconciliation batch stored in `pos_s02_z_reports` (81 rows). |

## 2. Metric Formulas and Thresholds

- **Average Ticket** = `net_sales` / `receipt_count`. Current week ending 2026-08-28 achieved $14.12 ($71,201.08 / 5,044 receipts).
- **Sales Variance (WoW)** = (`net_sales` - LAG(`net_sales`)) / LAG(`net_sales`). Rose +7.82% from prior week's $66,034.35.
- **Effective Tax Rate** = `tax_collected` / `net_sales`. Threshold stable at 8.50% ($6,053.13 / $71,201.08).
- **Guest Satisfaction** = Sourced from `zd_satisfaction_ratings` (536 rows) and `customer_surveys` (32 surveys, 192 responses).

## 3. Weekly Throughput and Sales

| Week Start | Week End | Receipt Count | Net Sales ($) | Tax Collected ($) |
| --- | --- | --- | --- | --- |
| 2026-08-01 | 2026-08-07 | 5,137 | 47,685.81 | 4,056.15 |
| 2026-08-08 | 2026-08-14 | 5,124 | 60,665.80 | 5,157.82 |
| 2026-08-15 | 2026-08-21 | 5,299 | 66,034.35 | 5,614.02 |
| 2026-08-22 | 2026-08-28 | 5,044 | 71,201.08 | 6,053.13 |

## 4. Ticket Status Encodings

| Stored Value | Meaning | Counts Toward Net Sales |
| --- | --- | --- |
| `pos_s02_tickets` | Completed POS register tickets (3,462 rows, $40,246.48). | Yes |
| `receipt_voids` | Line or ticket cancellations (414 rows). | No |
| `refunds` | Processed transaction refunds (48 rows, $352.00). | Deducted |

## 5. Reporting Caveats

- Simulation timestamp is 2026-08-28 17:00:00; week ending 2026-08-28 18:00:00 lacks the final hour of operating data.
- POS z-reports (`pos_s02_z_reports`) terminate on 2026-08-27; reconciliations for 2026-08-28 are pending close.
- Store operates in `America/Los_Angeles`; daily labor summaries (`labor_daily_summary_by_store`) must align to local store time.
- Survey rate tables (`view_survey_recipients_and_rate_2026_08_28`) contain 0 rows; evaluate satisfaction directly from Zendesk ratings.