# Store s07 Operations Review - Week Ending 2026-08-28 18:00:00

## 1. Terminology

| Term | Definition |
| --- | --- |
| Throughput | Completed guest transactions tallied in `receipt_count` or store-level POS `pos_s07_tickets`. |
| Net Sales | POS register transaction value excluding tax; reads `net_sales` in `weekly_store_sales_summary`. |
| Sales Variance | Week-over-week change in `net_sales` between consecutive operational weekly cycles. |
| Labor Hours | Productive shift time captured via `int_labor_hours` and `fct_time_punches`. |

## 2. Bespoke Metric Formulas

- **Sales Growth Rate** = (`net_sales` - LAG(`net_sales`)) / LAG(`net_sales`); week ending 2026-08-28 achieved $71,201.08 vs prior week $66,034.35 (+7.82%).
- **Average Ticket** = `net_sales` / `receipt_count`; store s07 standalone POS average ticket reads $11.66 across 2,284 tickets in `pos_s07_tickets` ($26,630.70 gross).
- **Tax Collection Ratio** = `tax_collected` / `net_sales`; benchmark is 8.50% ($6,053.13 tax on $71,201.08 net sales for week ending 2026-08-28).
- **Guest CSAT Index** = COUNT(`zd_satisfaction_ratings` = 'good') / COUNT(`zd_tickets`); evaluated against a minimum floor threshold of 88.0%.

## 3. Status Encodings

| Stored value | Meaning | Counts toward net sales |
| --- | --- | --- |
| `ACTIVE` | Valid, non-voided transaction in `receipts` or `pos_tickets_raw`. | Yes |
| `VOID` | Cancelled order before tender completion in `receipt_voids` (414 rows). | No |
| `REFUND` | Post-tender reversal in `refunds` (48 records, $352.00 total). | No |
| `ZREL` | Zero-price promotional reward scan tracked in `view_member_zrel_count_2026_08_28`. | No |

## 4. Reporting Caveats

- `pos_s07_z_reports` covers batches through 2026-08-27; metrics for 2026-08-28 reflect real-time register sessions up to simulation timestamp 17:00:00.
- Third-party delivery volume (`dd_orders`: 1,555 records, `ue_orders`: 1,516 records) dispatches via partner settlements and must not be double-counted against direct in-store register receipts.
- Historical receipt comparisons spanning July 2026 must query `receipts_archive_2026_07` (18,607 rows) separately from current production tables (`receipts`: 22,399 rows).
- Guest satisfaction data relies on 192 `survey_responses` across 32 `customer_surveys` and 536 `zd_satisfaction_ratings`; unrated tickets default to null CSAT score.