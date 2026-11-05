# Executive Scorecard Commentary - Week Ending 2026-08-14 18:00:00

## 1. Terminology

| Term | Definition |
| --- | --- |
| Net Sales | Weekly sales net of tax from `receipts.net_sales` across retail register channels. |
| Network Footprint | Total store fleet partitioned into operating `stores` (20) and executed `leases` (26). |
| Wholesale Billing | Commercial accounts invoiced through `wholesale_invoices` (133 orders, $39,900.00 total). |
| Royalty Base | Gross assessment basis captured across 24 `franchise_royalty_summary` records ($125,040.00). |

## 2. Bespoke Metric Formulas

- **Enterprise Net Sales Growth** = (`curr.net_sales` − `prev.net_sales`) ÷ `prev.net_sales`; grew 27.22% from $47,685.81 (wk ending 2026-08-07) to $60,665.80 (wk ending 2026-08-14).
- **Average Ticket Size** = `net_sales` ÷ `receipt_count`; rose from $9.28 (5,137 receipts) to $11.84 (5,124 receipts).
- **Enterprise Budget Attainment** = SUM(`fin_mart_daily_sales.gross_revenue`) ÷ `budget_amount` ($400,000.00 budget baseline in `fin_mart_budget_vs_actual`).
- **Store Expansion Conversion** = COUNT(`stores`) ÷ COUNT(`leases`); currently at 20 operating units against 26 secured properties across 12 franchisees.

## 3. Status Encodings

| Stored Value | Meaning | Counts Toward Scorecard |
| --- | --- | --- |
| `ACTIVE` | Operational store location across 3 regions and 6 districts (20 stores). | Yes |
| `ZREL` | Dormant or zero-activity customer profile flagged in loyalty audit views. | No |
| `PIPELINE` | Leased property holding awaiting build-out (6 net expansion sites). | No |

## 4. Reporting Caveats

- Retail receipt count declined by 13 transactions week-over-week (5,137 to 5,124) despite top-line sales growth.
- Wholesale revenue ($39,900.00 across 133 orders) and B2B invoices are reported separately from POS register receipts.
- Net tax collected jumped from $4,056.15 to $5,157.82 in lockstep with taxable sales volume.
- Drawer reconciliations log -$16.00 in cumulative cash variances across 108 records in `int_cash_variances`.