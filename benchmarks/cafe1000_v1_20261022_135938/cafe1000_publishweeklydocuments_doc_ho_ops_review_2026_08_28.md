# Head Office Consolidated Operations Review - Week Ending 2026-08-28 18:00:00

## 1. Terminology

| Term | Definition |
| --- | --- |
| Company Store | Corporate-operated retail store within the 26 `stores` logging POS tickets to `receipts`. |
| Franchise Unit | Store operated under one of 12 `franchisees` reporting daily via `franchise_daily_sales_reports`. |
| Net Sales | POS ticket gross revenue less sales tax, aggregated in `net_sales`. |
| Z-Report | End-of-day register balancing record logged in `pos_z_reports` (458 rows total). |

## 2. Bespoke Metric Formulas and Weekly Results

- **Consolidated Net Sales** = SUM(`net_sales`) across retail stores; 4-week totals: $47,685.81 (Wk 2026-08-01..08-07), $60,665.80 (Wk 2026-08-08..08-14), $66,034.35 (Wk 2026-08-15..08-21), and $71,201.08 (Wk 2026-08-22..08-28).
- **Network Receipt Count** = COUNT(`receipt_count`); weekly volumes ran at 5,137 (Wk 08-07), 5,124 (Wk 08-14), 5,299 (Wk 08-21), and 5,044 (Wk 08-28).
- **Effective Tax Rate** = SUM(`tax_collected`) ÷ SUM(`net_sales`); fixed rate of 8.50% ($6,053.13 tax on $71,201.08 net sales for week ending 2026-08-28).
- **Franchise Daily Average Ticket** = SUM(`gross_revenue`) ÷ COUNT(`records`); averages $57.81 ($18,732.00 total across 324 `franchise_daily_sales_reports`).

## 3. Status and Category Encodings

| Stored value | Meaning | Counts toward net sales |
| --- | --- | --- |
| `ZREL` | Zero-revenue loyalty reward release or zero-cost transaction in member ledger | No |
| `completed` | Fulfilled and tendered sale in `receipts` (22,399 rows, $263,248.00) | Yes |
| `void` | Ticket or line item cancelled prior to payment in `receipt_voids` (414 rows) | No |
| `refund` | Post-tender reversal in `refunds` (48 rows, $352.00) | No |

## 4. Reporting Caveats

- `franchise_daily_sales_reports` covers 2026-08-01 through 2026-08-27 (324 rows); reports for 2026-08-28 remain pending end-of-day sync.
- Current simulation database snapshot is 2026-08-28 17:00:00; activity between 17:00:00 and the 18:00:00 review cutoff is unrecorded.
- Non-POS channels are accounted for separately: 245 `wholesale_orders` ($73,500.00) and 1,042 `web_orders` ($51,123.00) do not flow into store `receipts`.
- 418 `goodwill_credits` ($4,250.00) and 418 `refund_requests` ($5,108.00) reside in customer support ticketing and do not debit daily POS register drawers.